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

from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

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


def bale_prf(secret: bytes, label: str, seed: bytes, length: int = 256) -> bytes:
    """
    Bale Android Actor MTProto PRF (verified bit-for-bit against live `ResponseDoDH`).

    A(0) = label + seed
    A(i+1) = HMAC-SHA256(secret, A(i))
    block(i) = SHA-256(secret || A(i+1) || label || seed)
    """
    p = label.encode("utf-8") + seed
    a = p
    out = b""
    while len(out) < length:
        a = hmac.new(secret, a, hashlib.sha256).digest()
        out += hashlib.sha256(secret + a + p).digest()
    return out[:length]


@dataclass
class ActorKeys:
    auth_id: int
    master_secret: bytes
    client_mac_key: bytes
    server_mac_key: bytes
    client_key: bytes
    server_key: bytes
    client_mac_key_2: bytes
    server_mac_key_2: bytes
    client_key_2: bytes
    server_key_2: bytes

    @classmethod
    def from_master_secret(cls, master_secret: bytes) -> ActorKeys:
        if len(master_secret) != 256:
            raise ValueError("master_secret must be 256 bytes")
        (auth_id,) = struct.unpack(">q", hashlib.sha256(master_secret).digest()[:8])
        return cls(
            auth_id=auth_id,
            master_secret=master_secret,
            client_mac_key=master_secret[0:32],
            server_mac_key=master_secret[32:64],
            client_key=master_secret[64:96],
            server_key=master_secret[96:128],
            client_mac_key_2=master_secret[128:160],
            server_mac_key_2=master_secret[160:192],
            client_key_2=master_secret[192:224],
            server_key_2=master_secret[224:256],
        )


def cbc_hmac_encrypt(
    enc_key: bytes,
    mac_key: bytes,
    header: bytes,
    iv: bytes,
    content: bytes,
) -> bytes:
    """Actor `CBCHmacBox.encryptPackage`: MAC-then-encrypt with AES-256-CBC + HMAC-SHA256."""
    if len(iv) != 16:
        raise ValueError("IV must be 16 bytes")
    total_len = 4 + len(content) + 32 + 1
    pad_len = (32 - (total_len % 32)) % 32
    total_len += pad_len

    buf = bytearray(total_len)
    buf[0:4] = struct.pack(">I", len(content))
    buf[4 : 4 + len(content)] = content
    mac = hmac.new(mac_key, header + iv + bytes(buf[: 4 + len(content)]), hashlib.sha256).digest()
    buf[4 + len(content) : 4 + len(content) + 32] = mac
    for i in range(pad_len):
        buf[total_len - pad_len - 1 + i] = pad_len
    buf[total_len - 1] = pad_len

    cipher = Cipher(algorithms.AES(enc_key), modes.CBC(iv))
    enc = cipher.encryptor()
    return enc.update(bytes(buf)) + enc.finalize()


def cbc_hmac_decrypt(
    enc_key: bytes,
    mac_key: bytes,
    header: bytes,
    iv: bytes,
    encrypted_content: bytes,
) -> bytes:
    """Actor `CBCHmacBox.decryptPackage`: decrypts and verifies HMAC-SHA256."""
    if len(iv) != 16:
        raise ValueError("IV must be 16 bytes")
    cipher = Cipher(algorithms.AES(enc_key), modes.CBC(iv))
    dec = cipher.decryptor()
    plain = dec.update(encrypted_content) + dec.finalize()
    (length,) = struct.unpack(">I", plain[:4])
    if 4 + length + 32 >= len(plain):
        raise ValueError("Corrupted CBCHmacBox length")
    expected_mac = hmac.new(
        mac_key, header + iv + plain[: 4 + length], hashlib.sha256
    ).digest()
    actual_mac = plain[4 + length : 4 + length + 32]
    if not hmac.compare_digest(expected_mac, actual_mac):
        raise ValueError("Invalid CBCHmacBox HMAC")
    return plain[4 : 4 + length]


def pack_encrypted_cbc(iv: bytes, ciphertext: bytes) -> bytes:
    return _encode_varint(len(iv)) + iv + _encode_varint(len(ciphertext)) + ciphertext


def unpack_encrypted_cbc(data: bytes) -> Tuple[bytes, bytes]:
    iv_len, off = _decode_varint(data, 0)
    iv = data[off : off + iv_len]
    off += iv_len
    ct_len, off = _decode_varint(data, off)
    ct = data[off : off + ct_len]
    return iv, ct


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
        self.keys: Optional[ActorKeys] = None
        self.session_id: int = int.from_bytes(os.urandom(8), "big", signed=False)
        self._out_seq = 0
        self._in_seq = 0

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

    async def create_auth_key(
        self,
        trusted_public_key_hex: str = ANDROID_TRUSTED_KEY_HEX,
    ) -> ActorKeys:
        """
        Runs the complete Actor MTProto DH exchange (`0xE0 -> 0xE1 -> 0xEA -> 0xE7`),
        verifies the 256-byte `client finished` digest bit-for-bit against the server,
        and caches `self.keys` (`auth_id` + 256-byte `master_secret`).
        """
        server_pub = bytes.fromhex(trusted_public_key_hex)
        key_id = hashlib.sha256(server_pub).digest()[:8]

        sa = await self.start_auth()
        if key_id not in sa.key_ids:
            raise RuntimeError(
                f"Trusted key_id {key_id.hex()} not offered by server: {[k.hex() for k in sa.key_ids]}"
            )

        priv = x25519.X25519PrivateKey.generate()
        pub = priv.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        client_nonce = os.urandom(32)
        dh = await self.request_dh(sa.random_id, key_id, client_nonce, pub)
        if dh.random_id != sa.random_id:
            raise RuntimeError("ResponseDoDH random_id mismatch")

        pre_master = priv.exchange(x25519.X25519PublicKey.from_public_bytes(server_pub))
        nonce = client_nonce + sa.server_nonce
        master_secret = bale_prf(pre_master, "master secret", nonce, 256)
        verify_local = bale_prf(master_secret, "client finished", nonce, 256)
        if not hmac.compare_digest(verify_local, dh.verify):
            raise RuntimeError("ResponseDoDH verify digest mismatch")

        self.keys = ActorKeys.from_master_secret(master_secret)
        self._out_seq = 0
        self._in_seq = 0
        return self.keys

    async def send_encrypted_message(
        self,
        payload: bytes,
        *,
        message_id: Optional[int] = None,
    ) -> int:
        """Encrypts and sends a `ProtoMessage` using Actor's double `CBCHmacBox`."""
        if self.keys is None:
            raise RuntimeError("Auth key not created yet; call create_auth_key() first")
        seq = self._out_seq
        self._out_seq += 1
        seq_bytes = struct.pack(">Q", seq)
        msg_id = (
            message_id
            if message_id is not None
            else int.from_bytes(os.urandom(8), "big", signed=False)
        )
        inner = struct.pack(">Q", msg_id) + _encode_varint(len(payload)) + payload

        iv2 = os.urandom(16)
        ct2 = cbc_hmac_encrypt(
            self.keys.client_key_2,
            self.keys.client_mac_key_2,
            seq_bytes,
            iv2,
            inner,
        )
        pkg2 = pack_encrypted_cbc(iv2, ct2)

        iv1 = os.urandom(16)
        ct1 = cbc_hmac_encrypt(
            self.keys.client_key,
            self.keys.client_mac_key,
            seq_bytes,
            iv1,
            pkg2,
        )
        pkg1 = pack_encrypted_cbc(iv1, ct1)

        enc_pkg = seq_bytes + _encode_varint(len(pkg1)) + pkg1
        outer = struct.pack(">qQ", self.keys.auth_id, self.session_id) + enc_pkg
        return await self._send_raw(HEADER_PROTO_PACKAGE, outer)

    async def recv_encrypted_message(self) -> Tuple[int, bytes]:
        """Receives and decrypts the next encrypted `ProtoMessage` `(message_id, payload)`."""
        if self.keys is None:
            raise RuntimeError("Auth key not created yet; call create_auth_key() first")
        for _ in range(8):
            frame = await self.read_frame()
            if frame.header == HEADER_ACK:
                continue
            if frame.header != HEADER_PROTO_PACKAGE:
                continue
            await self.send_ack(frame.package_index)
            data = frame.body
            auth_id, _sess_id, seq = struct.unpack(">qQQ", data[:24])
            if auth_id != self.keys.auth_id:
                raise RuntimeError("Unexpected auth_id in encrypted frame")
            seq_bytes = struct.pack(">Q", seq)
            plen, off = _decode_varint(data, 24)
            pkg1 = data[off : off + plen]
            iv1, ct1 = unpack_encrypted_cbc(pkg1)
            pkg2 = cbc_hmac_decrypt(
                self.keys.server_key,
                self.keys.server_mac_key,
                seq_bytes,
                iv1,
                ct1,
            )
            iv2, ct2 = unpack_encrypted_cbc(pkg2)
            inner = cbc_hmac_decrypt(
                self.keys.server_key_2,
                self.keys.server_mac_key_2,
                seq_bytes,
                iv2,
                ct2,
            )
            self._in_seq = seq + 1
            (msg_id,) = struct.unpack(">Q", inner[:8])
            mlen, moff = _decode_varint(inner, 8)
            return msg_id, inner[moff : moff + mlen]
        raise TimeoutError("Did not receive encrypted ProtoMessage")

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
