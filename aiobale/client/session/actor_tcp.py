from __future__ import annotations

import asyncio
import hashlib
import hmac
import os
import ssl
import struct
import zlib
from dataclasses import dataclass
from typing import List, Optional, Tuple

from .base import DEFAULT_TIMEOUT

HEADER_PROTO_PACKAGE = 0x00
HEADER_PING = 0x01
HEADER_PONG = 0x02
HEADER_ACK = 0x06
HEADER_HANDSHAKE_RESPONSE = 0xFE
HEADER_HANDSHAKE_REQUEST = 0xFF

# Actor MTProto inner ProtoStruct headers
PROTO_START_AUTH_REQ = 0xE0
PROTO_START_AUTH_RESP = 0xE1
PROTO_GET_SERVER_KEY_REQ = 0xE2
PROTO_GET_SERVER_KEY_RESP = 0xE3
PROTO_DH_REQ = 0xEA
PROTO_DH_RESP = 0xE7

ANDROID_DEFAULT_HOST = "rpc-ssl-c002.bale.ai"
ANDROID_DEFAULT_IP = "2.189.68.117"
ANDROID_DEFAULT_PORT = 443
ANDROID_TRUSTED_KEY_HEX = (
    "7675fdb8f3bad0df14e766973c2ab0cc0881063cc29f0d62e6ffaab1c9959f52"
)
ANDROID_KEY_ID = hashlib.sha256(bytes.fromhex(ANDROID_TRUSTED_KEY_HEX)).digest()[:8]


def _encode_varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def _decode_varint(data: bytes, offset: int) -> Tuple[int, int]:
    val = 0
    shift = 0
    while True:
        b = data[offset]
        offset += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, offset
        shift += 7


def prf_sha256(secret: bytes, label: str, seed: bytes, length: int = 256) -> bytes:
    """Actor MTProto PRF using HMAC-SHA256."""
    label_seed = label.encode("utf-8") + seed
    a = label_seed
    out = b""
    while len(out) < length:
        a = hmac.new(secret, a, hashlib.sha256).digest()
        out += hmac.new(secret, a + label_seed, hashlib.sha256).digest()
    return out[:length]


def pack_proto_package(
    payload: bytes,
    *,
    auth_id: int = 0,
    session_id: int = 0,
    message_id: int = 0,
) -> bytes:
    """Encodes an Actor `ProtoPackage`: authId(8) + sessionId(8) + messageId(8) + varint(len) + payload."""
    return (
        struct.pack(">QQQ", auth_id, session_id, message_id)
        + _encode_varint(len(payload))
        + payload
    )


def unpack_proto_package(data: bytes) -> Tuple[int, int, int, bytes]:
    """Decodes an Actor `ProtoPackage` into `(auth_id, session_id, message_id, payload)`."""
    if len(data) < 25:
        raise ValueError("ProtoPackage too short")
    auth_id, session_id, message_id = struct.unpack(">QQQ", data[:24])
    length, offset = _decode_varint(data, 24)
    return auth_id, session_id, message_id, data[offset : offset + length]


@dataclass
class StartAuthResult:
    random_id: bytes
    key_ids: List[bytes]
    server_nonce: bytes


def parse_start_auth_response(payload: bytes) -> StartAuthResult:
    """Parses Actor `ResponseStartAuth` (0xE1)."""
    if not payload or payload[0] != PROTO_START_AUTH_RESP:
        raise ValueError(f"Expected ResponseStartAuth (0xE1), got {payload[:1].hex()}")
    random_id = payload[1:9]
    nkeys, offset = _decode_varint(payload, 9)
    key_ids: List[bytes] = []
    for _ in range(nkeys):
        key_ids.append(payload[offset : offset + 8])
        offset += 8
    nonce_len, offset = _decode_varint(payload, offset)
    server_nonce = payload[offset : offset + nonce_len]
    return StartAuthResult(random_id=random_id, key_ids=key_ids, server_nonce=server_nonce)


def build_request_dh(
    random_id: bytes,
    key_id: bytes,
    client_nonce: bytes,
    client_public_key: bytes,
) -> bytes:
    """Builds Bale Actor `RequestDH` (0xEA) payload."""
    return (
        bytes([PROTO_DH_REQ])
        + random_id
        + key_id
        + _encode_varint(len(client_nonce))
        + client_nonce
        + _encode_varint(len(client_public_key))
        + client_public_key
    )


@dataclass
class DoDhResult:
    random_id: bytes
    verify: bytes
    verify_sign: bytes


def parse_do_dh_response(payload: bytes) -> DoDhResult:
    """Parses Bale Actor `ResponseDoDH` (0xE7)."""
    if not payload or payload[0] != PROTO_DH_RESP:
        raise ValueError(f"Expected ResponseDoDH (0xE7), got {payload[:1].hex()}")
    random_id = payload[1:9]
    vlen, offset = _decode_varint(payload, 9)
    verify = payload[offset : offset + vlen]
    offset += vlen
    slen, offset = _decode_varint(payload, offset)
    verify_sign = payload[offset : offset + slen]
    return DoDhResult(random_id=random_id, verify=verify, verify_sign=verify_sign)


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

    async def send_proto_package(
        self,
        body: bytes,
        *,
        auth_id: int = 0,
        session_id: int = 0,
        message_id: int = 0,
    ) -> int:
        """Sends an Actor `ProtoPackage` (0x00) frame."""
        pkg = pack_proto_package(
            body,
            auth_id=auth_id,
            session_id=session_id,
            message_id=message_id,
        )
        return await self._send_raw(HEADER_PROTO_PACKAGE, pkg)

    async def start_auth(self, random_id: Optional[bytes] = None) -> StartAuthResult:
        """Sends Actor `RequestStartAuth` (0xE0) and parses `ResponseStartAuth` (0xE1)."""
        rid = random_id if random_id is not None else os.urandom(8)
        if len(rid) != 8:
            raise ValueError("random_id must be exactly 8 bytes")
        await self.send_proto_package(bytes([PROTO_START_AUTH_REQ]) + rid)
        for _ in range(5):
            frame = await self.read_frame()
            if frame.header == HEADER_ACK:
                continue
            if frame.header == HEADER_PROTO_PACKAGE:
                await self.send_ack(frame.package_index)
                _, _, _, inner = unpack_proto_package(frame.body)
                return parse_start_auth_response(inner)
        raise TimeoutError("Did not receive ResponseStartAuth (0xE1)")

    async def request_dh(
        self,
        random_id: bytes,
        key_id: bytes,
        client_nonce: bytes,
        client_public_key: bytes,
    ) -> DoDhResult:
        """Sends Bale Actor `RequestDH` (0xEA) and parses `ResponseDoDH` (0xE7)."""
        req = build_request_dh(random_id, key_id, client_nonce, client_public_key)
        await self.send_proto_package(req)
        for _ in range(5):
            frame = await self.read_frame()
            if frame.header == HEADER_ACK:
                continue
            if frame.header == HEADER_PROTO_PACKAGE:
                await self.send_ack(frame.package_index)
                _, _, _, inner = unpack_proto_package(frame.body)
                return parse_do_dh_response(inner)
        raise TimeoutError("Did not receive ResponseDoDH (0xE7)")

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
