from __future__ import annotations

import asyncio
import hashlib
import os
import ssl
import struct
import zlib
from dataclasses import dataclass
from typing import Optional, Tuple

from .base import DEFAULT_TIMEOUT

HEADER_PROTO_PACKAGE = 0x00
HEADER_PING = 0x01
HEADER_PONG = 0x02
HEADER_ACK = 0x06
HEADER_HANDSHAKE_RESPONSE = 0xFE
HEADER_HANDSHAKE_REQUEST = 0xFF

ANDROID_DEFAULT_HOST = "rpc-ssl-c002.bale.ai"
ANDROID_DEFAULT_IP = "2.189.68.117"
ANDROID_DEFAULT_PORT = 443


@dataclass
class ActorFrame:
    package_index: int
    header: int
    body: bytes
    crc32: int

    def verify_crc(self) -> bool:
        return (zlib.crc32(self.body) & 0xFFFFFFFF) == self.crc32


def pack_actor_frame(package_index: int, header: int, body: bytes) -> bytes:
    """Packs an Actor MTProto TCP frame: index(4B) + header(1B) + size(4B) + body + crc32(body, 4B)."""
    inner = struct.pack(">IBI", package_index, header, len(body)) + body
    crc = zlib.crc32(body) & 0xFFFFFFFF
    return inner + struct.pack(">I", crc)


def unpack_actor_frame(data: bytes) -> ActorFrame:
    """Unpacks a complete Actor MTProto TCP frame."""
    if len(data) < 13:
        raise ValueError("Actor frame too short")
    pkg_idx, header, size = struct.unpack(">IBI", data[:9])
    if len(data) < 9 + size + 4:
        raise ValueError("Incomplete Actor frame payload")
    body = data[9 : 9 + size]
    (crc,) = struct.unpack(">I", data[9 + size : 9 + size + 4])
    return ActorFrame(package_index=pkg_idx, header=header, body=body, crc32=crc)


class ActorTcpSession:
    """
    Async Actor MTProto TCP+TLS transport for Bale Android endpoints
    (e.g., `rpc-ssl-c002.bale.ai:443`).

    Currently supports:
    - TLS connection with SNI + known IP fallback
    - `HandshakeRequest` (0xFF) / `HandshakeResponse` (0xFE) with SHA-256 verification
    - `Ack` (0x06)
    - `Ping` (0x01) / `Pong` (0x02)
    - Raw `ProtoPackage` (0x00) frame sending/receiving
    """

    def __init__(
        self,
        host: str = ANDROID_DEFAULT_HOST,
        ip: Optional[str] = ANDROID_DEFAULT_IP,
        port: int = ANDROID_DEFAULT_PORT,
        timeout: float = DEFAULT_TIMEOUT,
        verify_tls: bool = False,
    ) -> None:
        self.host = host
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.verify_tls = verify_tls

        self._reader: Optional[asyncio.StreamReader] = None
        self._writer: Optional[asyncio.StreamWriter] = None
        self._pkg_index = 0
        self.server_time_ms: Optional[int] = None
        self.peer_cert_sha256: Optional[str] = None
        self.connected = False

    def _next_index(self) -> int:
        idx = self._pkg_index
        self._pkg_index += 1
        return idx

    def _build_ssl_context(self) -> ssl.SSLContext:
        ctx = ssl.create_default_context()
        if not self.verify_tls:
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
        return ctx

    async def connect(self) -> Tuple[int, int, int]:
        """Opens TLS connection and completes Actor HandshakeRequest/HandshakeResponse."""
        target = self.ip or self.host
        ctx = self._build_ssl_context()
        self._reader, self._writer = await asyncio.wait_for(
            asyncio.open_connection(
                target,
                self.port,
                ssl=ctx,
                server_hostname=self.host,
            ),
            timeout=self.timeout,
        )

        ssl_obj = self._writer.get_extra_info("ssl_object")
        if ssl_obj is not None:
            der = ssl_obj.getpeercert(binary_form=True)
            if der:
                self.peer_cert_sha256 = hashlib.sha256(der).hexdigest()

        self._pkg_index = 0
        rnd = os.urandom(32)
        hs_body = bytes([1, 1, 1]) + struct.pack(">I", len(rnd)) + rnd
        await self._send_raw(HEADER_HANDSHAKE_REQUEST, hs_body)

        frame = await self.read_frame()
        if frame.header != HEADER_HANDSHAKE_RESPONSE or len(frame.body) < 35:
            raise RuntimeError(f"Unexpected handshake response header: {hex(frame.header)}")
        if not frame.verify_crc():
            raise RuntimeError("Invalid CRC32 on HandshakeResponse")

        proto_ver, api_major, api_minor = frame.body[0], frame.body[1], frame.body[2]
        expected_hash = hashlib.sha256(rnd).digest()
        if frame.body[3:35] != expected_hash:
            raise RuntimeError("HandshakeResponse SHA-256 mismatch")

        if len(frame.body) >= 43:
            (self.server_time_ms,) = struct.unpack(">Q", frame.body[35:43])

        await self.send_ack(frame.package_index)
        self.connected = True
        return proto_ver, api_major, api_minor

    async def _send_raw(self, header: int, body: bytes) -> int:
        if self._writer is None:
            raise RuntimeError("ActorTcpSession is not connected")
        idx = self._next_index()
        self._writer.write(pack_actor_frame(idx, header, body))
        await self._writer.drain()
        return idx

    async def read_frame(self) -> ActorFrame:
        if self._reader is None:
            raise RuntimeError("ActorTcpSession is not connected")
        hdr = await asyncio.wait_for(self._reader.readexactly(9), timeout=self.timeout)
        pkg_idx, header, size = struct.unpack(">IBI", hdr)
        rest = await asyncio.wait_for(self._reader.readexactly(size + 4), timeout=self.timeout)
        body = rest[:size]
        (crc,) = struct.unpack(">I", rest[size:])
        return ActorFrame(package_index=pkg_idx, header=header, body=body, crc32=crc)

    async def send_ack(self, received_package_index: int) -> None:
        if self._writer is None:
            raise RuntimeError("ActorTcpSession is not connected")
        self._writer.write(
            pack_actor_frame(0, HEADER_ACK, struct.pack(">I", received_package_index))
        )
        await self._writer.drain()

    async def ping(self, random_id: Optional[int] = None) -> bytes:
        """Sends Actor Ping (0x01) and waits for Pong (0x02)."""
        if random_id is None:
            random_id = int.from_bytes(os.urandom(8), "big")
        await self._send_raw(HEADER_PING, struct.pack(">Q", random_id))
        expected = struct.pack(">Q", random_id)
        for _ in range(5):
            frame = await self.read_frame()
            if frame.header == HEADER_ACK:
                continue
            if frame.header == HEADER_PONG and frame.body.startswith(expected):
                return frame.body
        raise TimeoutError("Did not receive matching Pong from Bale Android server")

    async def send_proto_package(self, body: bytes) -> int:
        """Sends a raw ProtoPackage (0x00) frame."""
        return await self._send_raw(HEADER_PROTO_PACKAGE, body)

    async def close(self) -> None:
        self.connected = False
        if self._writer is not None:
            self._writer.close()
            try:
                await self._writer.wait_closed()
            except Exception:
                pass
            self._writer = None
        self._reader = None
