from __future__ import annotations

import asyncio
import gzip
import hashlib
import hmac
import json
import os
import ssl
import struct
import uuid
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, AsyncGenerator, Callable, Dict, List, Optional, Tuple, Union

import aiohttp

from ...exceptions import AiobaleError, BaleError
from ...utils import ProtoBuf
from .base import DEFAULT_TIMEOUT


def _require_cryptography():
    """Lazy-imports `cryptography` so Web transport installs on Pydroid 3 / Termux without Rust/OpenSSL."""
    try:
        from cryptography.hazmat.primitives.asymmetric import x25519
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    except ImportError as exc:
        raise ImportError(
            "Android TCP+TLS transport requires the optional 'cryptography' dependency. "
            "Install it with: pip install 'aiobale-py[android]'"
        ) from exc
    return Cipher, algorithms, modes, x25519, Encoding, PublicFormat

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

# Encrypted session / RPC headers
PROTO_RPC_REQUEST = 0x01
PROTO_RPC_OK = 0x01
PROTO_RPC_ERROR = 0x02
PROTO_REQUEST_BOX = 0x03
PROTO_RESPONSE_BOX = 0x04
PROTO_UPDATE_BOX = 0x05
PROTO_REQUEST_ACK = 0x09
PROTO_CONTAINER = 0x0A
PROTO_NEW_SESSION = 0x0C
PROTO_SESSION_HELLO = 0x0F
PROTO_SESSION_LOST = 0x10
PROTO_RPC_HEADER = 63639
PROTO_RPC_OK_HEADER = 63640
PROTO_UPDATE_HEADER = 12578  # 0x00003122 (UpdateProto)

ANDROID_DEFAULT_HOST = "rpc-ssl-c002.bale.ai"
ANDROID_DEFAULT_IP = "2.189.68.117"
ANDROID_DEFAULT_PORT = 443
DEFAULT_ANDROID_APP_VERSION = 193962
DEFAULT_ANDROID_SDK_VERSION = 34
DEFAULT_ANDROID_OS_TYPE = "Android"
DEFAULT_ANDROID_OS_VERSION = "14"
DEFAULT_ANDROID_DEVICE_MODEL = "SM-A546E"
DEFAULT_ANDROID_USER_AGENT = "Bale-Android/14"
DEFAULT_ANDROID_ENDPOINTS: Tuple[Tuple[str, int, str], ...] = (
    ("rpc-ssl-c002.bale.ai", 443, "2.189.68.117"),
    ("rpc-ssl-c001.bale.ai", 443, "2.189.68.117"),
    ("rpc-ssl.bale.ai", 443, "2.189.68.126"),
    ("ep.bale.ai", 443, "2.189.68.126"),
    ("rpc-ssl-c002.ble.ir", 443, "2.189.68.117"),
)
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

    Cipher, algorithms, modes, _, _, _ = _require_cryptography()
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
    Cipher, algorithms, modes, _, _, _ = _require_cryptography()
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


def encode_bser_bytes(field: int, data: bytes) -> bytes:
    """Encodes a length-delimited Bser/Protobuf field `(field << 3 | 2) + varint(len) + data`."""
    return _encode_varint((field << 3) | 2) + _encode_varint(len(data)) + data


def encode_bser_varint(field: int, value: int) -> bytes:
    """Encodes a varint Bser/Protobuf field `(field << 3 | 0) + varint(value)`."""
    return _encode_varint(field << 3) + _encode_varint(value & 0xFFFFFFFFFFFFFFFF)


def encode_android_metadata(
    session_id: int,
    *,
    app_version: int = DEFAULT_ANDROID_APP_VERSION,
    sdk_version: int = DEFAULT_ANDROID_SDK_VERSION,
    os_type: str = DEFAULT_ANDROID_OS_TYPE,
    os_version: str = DEFAULT_ANDROID_OS_VERSION,
) -> bytes:
    """
    Encodes Bale Android `MapValue` (`j41` / `k41`) metadata attached as field 3 of `xpk`.
    Prevents Bale's backend from treating `StartPhoneAuth` as an outdated Android client.
    """
    def _wrap_string(val: str) -> bytes:
        return encode_bser_varint(1, 1) + encode_bser_bytes(2, encode_bser_bytes(1, val.encode("utf-8")))

    def _wrap_int32(val: int) -> bytes:
        return encode_bser_varint(1, 2) + encode_bser_bytes(2, encode_bser_varint(1, val))

    def _wrap_int64(val: int) -> bytes:
        return encode_bser_varint(1, 3) + encode_bser_bytes(2, encode_bser_varint(1, val))

    items = [
        ("sdk_version", _wrap_int32(sdk_version)),
        ("app_version", _wrap_int32(app_version)),
        ("session_id", _wrap_int64(session_id)),
        ("os_type", _wrap_string(os_type)),
        ("os_version", _wrap_string(os_version)),
    ]
    out = bytearray()
    for key, wrapped_val in items:
        item = encode_bser_bytes(1, key.encode("utf-8")) + encode_bser_bytes(2, wrapped_val)
        out += encode_bser_bytes(1, item)
    return bytes(out)


def build_proto_rpc_box(
    method: str,
    payload: bytes,
    *,
    header: int = PROTO_RPC_HEADER,
    metadata: Optional[bytes] = None,
) -> bytes:
    """
    Wraps a Bale gRPC/Protobuf RPC call inside Actor `RequestBox(RpcRequest(63639, Proto))`.

    `method` must include a leading slash (e.g., `"/bale.auth.v1.Auth/StartPhoneAuth"`).
    """
    xpk = encode_bser_bytes(1, method.encode("utf-8")) + encode_bser_bytes(2, payload)
    if metadata:
        xpk += encode_bser_bytes(3, metadata)
    p8l = bytes([PROTO_RPC_REQUEST]) + struct.pack(">I", header) + _encode_varint(len(xpk)) + xpk
    return bytes([PROTO_REQUEST_BOX]) + _encode_varint(len(p8l)) + p8l


@dataclass
class ActorRpcResponse:
    request_message_id: int
    is_ok: bool
    code_or_header: int
    data: bytes = b""
    error_tag: str = ""
    error_message: str = ""
    can_try_again: bool = False
    extra_data: bytes = b""
    user_message: str = ""


def _maybe_gunzip(data: bytes) -> bytes:
    if data[:2] == b"\x1f\x8b":
        return gzip.decompress(data)
    return data


def _read_len_bytes(data: bytes, offset: int) -> Tuple[bytes, int]:
    length, offset = _decode_varint(data, offset)
    return data[offset : offset + length], offset + length


def parse_response_box(payload: bytes) -> ActorRpcResponse:
    """
    Parses Actor `ResponseBox` (0x04), automatically decompressing gzip inner payloads
    and decoding `RpcOk` (0x01) or `RpcError` (0x02).
    """
    if not payload or payload[0] != PROTO_RESPONSE_BOX:
        raise ValueError(f"Expected ResponseBox (0x04), got {payload[:1].hex()}")
    (req_msg_id,) = struct.unpack(">Q", payload[1:9])
    inner, _ = _read_len_bytes(payload, 9)
    inner = _maybe_gunzip(inner)
    if not inner:
        raise ValueError("Empty ResponseBox inner payload")
    kind = inner[0]
    if kind == PROTO_RPC_OK:
        (hdr,) = struct.unpack(">I", inner[1:5])
        body, _ = _read_len_bytes(inner, 5)
        return ActorRpcResponse(
            request_message_id=req_msg_id,
            is_ok=True,
            code_or_header=hdr,
            data=body,
        )
    if kind == PROTO_RPC_ERROR:
        (code,) = struct.unpack(">I", inner[1:5])
        tag_b, off = _read_len_bytes(inner, 5)
        msg_b, off = _read_len_bytes(inner, off)
        can_retry = bool(inner[off]) if off < len(inner) else False
        off += 1
        extra_b, off = _read_len_bytes(inner, off) if off < len(inner) else (b"", off)
        user_b, _ = _read_len_bytes(inner, off) if off < len(inner) else (b"", off)
        return ActorRpcResponse(
            request_message_id=req_msg_id,
            is_ok=False,
            code_or_header=code,
            error_tag=tag_b.decode("utf-8", errors="replace"),
            error_message=msg_b.decode("utf-8", errors="replace"),
            can_try_again=can_retry,
            extra_data=extra_b,
            user_message=user_b.decode("utf-8", errors="replace"),
        )
    raise ValueError(f"Unexpected ResponseBox inner type: {hex(kind)}")


def parse_update_box(payload: bytes) -> bytes:
    """Extracts the raw inner update bytes from Actor `UpdateBox` (0x05)."""
    if not payload or payload[0] != PROTO_UPDATE_BOX:
        raise ValueError(f"Expected UpdateBox (0x05), got {payload[:1].hex()}")
    body, _ = _read_len_bytes(payload, 1)
    return body


def parse_proto_update(raw_update: bytes) -> Tuple[int, bytes]:
    """
    Strips the 4-byte Actor update header (e.g. `0x00003122` = `12578` = `UpdateProto`)
    and varint length prefix from an `UpdateBox` body, returning `(update_header, proto_bytes)`.
    """
    if len(raw_update) < 5:
        raise ValueError("Update payload too short")
    (header,) = struct.unpack(">I", raw_update[:4])
    proto_bytes, _ = _read_len_bytes(raw_update, 4)
    return header, proto_bytes


def unwrap_response_proto(data: bytes) -> bytes:
    """Extracts field 1 (raw protobuf response bytes) from an Android `ResponseProto` wrapper."""
    from ...utils.protobuf import _parse_protobuf_fields

    for field_no, wire_type, val in _parse_protobuf_fields(data):
        if field_no == 1 and wire_type == 2:
            return val
    return data


def unpack_container(payload: bytes) -> List[Tuple[int, bytes]]:
    """Unpacks an Actor `Container` (0x0A) into a list of `(message_id, body)` tuples."""
    if not payload or payload[0] != PROTO_CONTAINER:
        raise ValueError(f"Expected Container (0x0A), got {payload[:1].hex()}")
    count, offset = _decode_varint(payload, 1)
    items: List[Tuple[int, bytes]] = []
    for _ in range(count):
        (msg_id,) = struct.unpack(">Q", payload[offset : offset + 8])
        offset += 8
        body, offset = _read_len_bytes(payload, offset)
        items.append((msg_id, body))
    return items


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
        app_version: int = DEFAULT_ANDROID_APP_VERSION,
        sdk_version: int = DEFAULT_ANDROID_SDK_VERSION,
        os_type: str = DEFAULT_ANDROID_OS_TYPE,
        os_version: str = DEFAULT_ANDROID_OS_VERSION,
        user_agent: str = DEFAULT_ANDROID_USER_AGENT,
        proxy: Optional[str] = None,
        endpoints: Optional[List[Tuple[str, int, Optional[str]]]] = None,
        pinned_cert_sha256: Optional[str] = None,
        device_hash: Optional[str] = None,
        device_model: str = DEFAULT_ANDROID_DEVICE_MODEL,
    ) -> None:
        self.host = host
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.verify_tls = verify_tls
        self.app_version = app_version
        self.sdk_version = sdk_version
        self.os_type = os_type
        self.os_version = os_version
        self.user_agent = user_agent
        self.proxy = proxy
        self.endpoints = list(endpoints) if endpoints is not None else list(DEFAULT_ANDROID_ENDPOINTS)
        self.pinned_cert_sha256 = pinned_cert_sha256.lower() if pinned_cert_sha256 else None
        self.device_hash = device_hash or str(uuid.uuid4())
        self.device_model = device_model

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
        self._next_msg_id = 1
        self._client = None
        self.encoder = ProtoBuf().encode
        self.decoder = ProtoBuf().decode
        self._keepalive_task: Optional[asyncio.Task] = None
        self._reader_task: Optional[asyncio.Task] = None
        self._pending_rpcs: Dict[int, asyncio.Future] = {}
        self._update_callback: Optional[Callable[[bytes], Any]] = None
        self._received_msg_ids: List[int] = []
        self._pending_ack_ids: List[int] = []

    def _bind_client(self, client) -> None:
        self._client = client

    def set_update_callback(self, callback: Callable[[bytes], Any]) -> None:
        self._update_callback = callback

    def decode_result(self, result: Any, method) -> Any:
        result["method_data"] = method
        return method.__returning__.model_validate(result, context={"client": self._client})

    @property
    def running(self) -> bool:
        return self.connected

    def is_closed(self) -> bool:
        return not self.connected

    def _alloc_msg_id(self) -> int:
        mid = self._next_msg_id
        self._next_msg_id += 1
        return mid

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

    def _candidate_endpoints(self) -> List[Tuple[str, int, Optional[str]]]:
        candidates: List[Tuple[str, int, Optional[str]]] = [(self.host, self.port, self.ip)]
        for ep in self.endpoints:
            if ep not in candidates:
                candidates.append(ep)
        return candidates

    def _verify_cert_pin(self) -> None:
        if self.pinned_cert_sha256:
            if not self.peer_cert_sha256 or self.peer_cert_sha256.lower() != self.pinned_cert_sha256:
                raise ssl.SSLError(
                    f"TLS certificate pin mismatch: expected {self.pinned_cert_sha256}, "
                    f"got {self.peer_cert_sha256}"
                )

    async def connect(self) -> Tuple[int, int, int]:
        """Opens TLS connection with endpoint fallback + optional cert pinning and completes Actor handshake."""
        ctx = self._build_ssl_context()
        last_exc: Optional[Exception] = None
        for host, port, ip in self._candidate_endpoints():
            target = ip or host
            try:
                self._reader, self._writer = await asyncio.wait_for(
                    asyncio.open_connection(
                        target,
                        port,
                        ssl=ctx,
                        server_hostname=host,
                    ),
                    timeout=self.timeout,
                )
                self.host = host
                self.port = port
                self.ip = ip
                break
            except (OSError, TimeoutError, asyncio.TimeoutError) as exc:
                last_exc = exc
                self._reader = None
                self._writer = None
        else:
            raise last_exc or ConnectionError("Failed to connect to any Bale Android endpoint")

        ssl_obj = self._writer.get_extra_info("ssl_object")
        if ssl_obj is not None:
            der = ssl_obj.getpeercert(binary_form=True)
            if der:
                self.peer_cert_sha256 = hashlib.sha256(der).hexdigest()
        try:
            self._verify_cert_pin()
        except ssl.SSLError:
            self._writer.close()
            try:
                await self._writer.wait_closed()
            except Exception:
                pass
            self._writer = None
            self._reader = None
            raise

        self._pkg_index = 0
        rnd = os.urandom(32)
        hs_body = bytes([7, 7, 0]) + struct.pack(">I", len(rnd)) + rnd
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

        _, _, _, x25519, Encoding, PublicFormat = _require_cryptography()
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
        """Encrypts and sends a `ProtoMessage` using Bale's single-layer `CBCHmacBox`."""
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

        iv = os.urandom(16)
        ct = cbc_hmac_encrypt(
            self.keys.client_key,
            self.keys.client_mac_key,
            seq_bytes,
            iv,
            inner,
        )
        pkg = pack_encrypted_cbc(iv, ct)

        enc_pkg = seq_bytes + _encode_varint(len(pkg)) + pkg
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
            pkg = data[off : off + plen]
            iv, ct = unpack_encrypted_cbc(pkg)
            inner = cbc_hmac_decrypt(
                self.keys.server_key,
                self.keys.server_mac_key,
                seq_bytes,
                iv,
                ct,
            )
            self._in_seq = seq + 1
            (msg_id,) = struct.unpack(">Q", inner[:8])
            mlen, moff = _decode_varint(inner, 8)
            return msg_id, inner[moff : moff + mlen]
        raise TimeoutError("Did not receive encrypted ProtoMessage")

    async def send_session_hello(self) -> Tuple[int, int]:
        """Sends `SessionHello` (0x0F) and waits for `NewSession` (0x0C)."""
        mid = self._alloc_msg_id()
        await self.send_encrypted_message(bytes([PROTO_SESSION_HELLO]), message_id=mid)
        for _ in range(5):
            _, payload = await self.recv_encrypted_message()
            if payload and payload[0] == PROTO_NEW_SESSION and len(payload) >= 17:
                server_sid, first_msg_id = struct.unpack(">QQ", payload[1:17])
                return server_sid, first_msg_id
        raise TimeoutError("Did not receive NewSession (0x0C)")

    async def ensure_encrypted_session(
        self,
        trusted_public_key_hex: str = ANDROID_TRUSTED_KEY_HEX,
    ) -> Tuple[int, int]:
        """
        Ensures an authenticated encrypted Actor MTProto session is live:
        1. Connects and creates the DH auth key on a key-exchange socket (if needed).
        2. Reconnects on a fresh TCP+TLS socket with handshake `(7, 7, 0)`.
        3. Sends `SessionHello` (0x0F) and returns `(server_session_id, first_msg_id)`.
        """
        if self.keys is None:
            if not self.connected:
                await self.connect()
            keys = await self.create_auth_key(trusted_public_key_hex=trusted_public_key_hex)
            await self.close()
            self.keys = ActorKeys.from_master_secret(keys.master_secret)
            self.session_id = int.from_bytes(os.urandom(8), "big", signed=False)
            self._out_seq = 0
            self._in_seq = 0
            self._next_msg_id = 1
        if not self.connected:
            await self.connect()
        return await self.send_session_hello()

    async def _dispatch_update(self, raw_update: bytes) -> None:
        if self._update_callback is not None:
            res = self._update_callback(raw_update)
            if asyncio.iscoroutine(res):
                await res
            return
        if self._client is not None and hasattr(self._client, "handle_update"):
            try:
                uhdr, proto_bytes = parse_proto_update(raw_update)
                if uhdr == PROTO_UPDATE_HEADER and proto_bytes:
                    decoded = self.decoder(proto_bytes)
                    await self._client.handle_update(decoded)
            except Exception:
                pass

    async def _iter_inner_messages(self, payload: bytes) -> List[Tuple[int, bytes]]:
        if payload and payload[0] == PROTO_CONTAINER:
            out: List[Tuple[int, bytes]] = []
            for sub_mid, sub_body in unpack_container(payload):
                out.extend(await self._iter_inner_messages(sub_body) if sub_body and sub_body[0] == PROTO_CONTAINER else [(sub_mid, sub_body)])
            return out
        return [(0, payload)]

    async def call_proto_rpc(
        self,
        method: str,
        payload: bytes = b"",
        *,
        header: int = PROTO_RPC_HEADER,
        max_frames: int = 8,
        retry_on_disconnect: bool = True,
    ) -> ActorRpcResponse:
        """
        Sends an encrypted Bale Proto RPC over the live Android Actor TCP+TLS session
        and returns the decoded `ActorRpcResponse` (`RpcOk` or `RpcError`).
        Automatically unpacks `Container (0x0A)`, forwards `UpdateBox (0x05)`,
        and reconnects once if the socket drops.
        """
        if self.keys is None or not self.connected:
            await self.ensure_encrypted_session()
        req_mid = self._alloc_msg_id()
        meta = encode_android_metadata(
            self.session_id,
            app_version=self.app_version,
            sdk_version=self.sdk_version,
            os_type=self.os_type,
            os_version=self.os_version,
        )
        box = build_proto_rpc_box(method, payload, header=header, metadata=meta)
        if self._reader_task is not None and not self._reader_task.done():
            loop = asyncio.get_running_loop()
            fut: asyncio.Future = loop.create_future()
            self._pending_rpcs[req_mid] = fut
            try:
                await self.send_encrypted_message(box, message_id=req_mid)
                return await asyncio.wait_for(fut, timeout=self.timeout)
            finally:
                self._pending_rpcs.pop(req_mid, None)
        try:
            await self.send_encrypted_message(box, message_id=req_mid)
            for _ in range(max_frames):
                msg_id, inner = await self.recv_encrypted_message()
                if msg_id:
                    self._received_msg_ids.append(msg_id)
                    self._pending_ack_ids.append(msg_id)
                for _sub_id, item in await self._iter_inner_messages(inner):
                    if not item:
                        continue
                    hdr = item[0]
                    if hdr == PROTO_RESPONSE_BOX:
                        resp = parse_response_box(item)
                        if resp.request_message_id == req_mid:
                            await self.flush_acks()
                            return resp
                    elif hdr == PROTO_UPDATE_BOX:
                        await self._dispatch_update(parse_update_box(item))
                    elif hdr == PROTO_SESSION_LOST:
                        await self.send_session_hello()
        except (ConnectionError, asyncio.IncompleteReadError, OSError):
            if retry_on_disconnect and self.keys is not None:
                await self.close()
                await self.connect()
                self._out_seq = 0
                self._in_seq = 0
                await self.send_session_hello()
                return await self.call_proto_rpc(
                    method,
                    payload,
                    header=header,
                    max_frames=max_frames,
                    retry_on_disconnect=False,
                )
            raise
        raise TimeoutError(f"Did not receive ResponseBox for {method} (msg_id={req_mid})")

    async def make_request(self, method) -> Any:
        """
        `BaseSession`-compatible RPC entry point for `Client(transport="android")`.
        Serializes `BaleMethod` with protobuf, sends it over encrypted Actor TCP+TLS,
        raises `BaleError` on `RpcError`, and validates `RpcOk` into `method.__returning__`.
        """
        if self.keys is None or not self.connected:
            await self.ensure_encrypted_session()
        service = method.__service__
        rpc_method = method.__method__
        full_method = f"/{service}/{rpc_method}"
        data = method.model_dump(by_alias=True, exclude_none=True)
        payload = self.encoder(data)
        resp = await self.call_proto_rpc(full_method, payload)
        if not resp.is_ok:
            raise BaleError(resp.error_message or resp.error_tag, resp.code_or_header)
        if method.__returning__ is None:
            return resp.data
        decoded = self.decoder(resp.data)
        if (
            isinstance(decoded, dict)
            and isinstance(decoded.get("1"), dict)
            and set(decoded.keys()).issubset({"1", "2"})
        ):
            decoded = decoded["1"]
        return self.decode_result(decoded, method)

    async def post(
        self,
        method,
        just_bale_type: bool = False,
        token: Optional[str] = None,
    ) -> Union[bytes, str, Any]:
        """Delegates HTTP-style `Client.make_request` calls to encrypted Actor TCP+TLS."""
        return await self.make_request(method)

    def save_session(self, path: Union[str, Path]) -> Path:
        """Persists Android Actor MTProto auth keys and metadata to a JSON file."""
        if self.keys is None:
            raise RuntimeError("No auth key to save; call ensure_encrypted_session() first")
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "host": self.host,
            "ip": self.ip,
            "port": self.port,
            "auth_id": self.keys.auth_id,
            "master_secret_hex": self.keys.master_secret.hex(),
            "session_id": self.session_id,
            "app_version": self.app_version,
            "sdk_version": self.sdk_version,
            "os_type": self.os_type,
            "os_version": self.os_version,
            "user_agent": self.user_agent,
            "device_hash": self.device_hash,
            "device_model": self.device_model,
        }
        target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return target

    @classmethod
    def load_session(
        cls,
        path: Union[str, Path],
        *,
        timeout: float = DEFAULT_TIMEOUT,
        verify_tls: bool = False,
        proxy: Optional[str] = None,
        user_agent: Optional[str] = None,
    ) -> ActorTcpSession:
        """Restores an `ActorTcpSession` (with cached auth keys) from a JSON file."""
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        sess = cls(
            host=data.get("host", ANDROID_DEFAULT_HOST),
            ip=data.get("ip", ANDROID_DEFAULT_IP),
            port=int(data.get("port", ANDROID_DEFAULT_PORT)),
            timeout=timeout,
            verify_tls=verify_tls,
            app_version=int(data.get("app_version", DEFAULT_ANDROID_APP_VERSION)),
            sdk_version=int(data.get("sdk_version", DEFAULT_ANDROID_SDK_VERSION)),
            os_type=data.get("os_type", DEFAULT_ANDROID_OS_TYPE),
            os_version=data.get("os_version", DEFAULT_ANDROID_OS_VERSION),
            user_agent=user_agent or data.get("user_agent", DEFAULT_ANDROID_USER_AGENT),
            proxy=proxy,
            device_hash=data.get("device_hash"),
            device_model=data.get("device_model", DEFAULT_ANDROID_DEVICE_MODEL),
        )
        sess.keys = ActorKeys.from_master_secret(bytes.fromhex(data["master_secret_hex"]))
        sess.session_id = int(data["session_id"])
        return sess

    async def send_message_ack(self, message_id: int) -> int:
        """Sends Actor `gni` (`0x09`) acknowledgement for a received encrypted message."""
        if self.keys is None:
            raise RuntimeError("Auth key not created yet; call ensure_encrypted_session() first")
        ack_payload = bytes([PROTO_REQUEST_ACK]) + struct.pack(">Q", message_id & 0xFFFFFFFFFFFFFFFF)
        return await self.send_encrypted_message(ack_payload, message_id=self._alloc_msg_id())

    async def flush_acks(self) -> int:
        """Sends queued `MessageAck` notifications for received server message IDs."""
        if not self._pending_ack_ids or not self.connected or self.keys is None:
            return 0
        ids = self._pending_ack_ids[:]
        self._pending_ack_ids.clear()
        count = 0
        for mid in ids:
            await self.send_message_ack(mid)
            count += 1
        return count

    def start_listening(self) -> asyncio.Task:
        """Starts the background reader loop to dispatch `UpdateBox` and multiplex RPCs."""
        if self._reader_task is None or self._reader_task.done():
            self._reader_task = asyncio.create_task(self._reader_loop())
        return self._reader_task

    async def _reader_loop(self) -> None:
        while self.connected:
            try:
                msg_id, inner = await self.recv_encrypted_message()
            except TimeoutError:
                continue
            except asyncio.CancelledError:
                break
            except Exception as exc:
                for fut in list(self._pending_rpcs.values()):
                    if not fut.done():
                        fut.set_exception(exc)
                self._pending_rpcs.clear()
                break
            if msg_id:
                self._received_msg_ids.append(msg_id)
                self._pending_ack_ids.append(msg_id)
            for _sub_id, item in await self._iter_inner_messages(inner):
                if not item:
                    continue
                hdr = item[0]
                if hdr == PROTO_RESPONSE_BOX:
                    resp = parse_response_box(item)
                    fut = self._pending_rpcs.pop(resp.request_message_id, None)
                    if fut is not None and not fut.done():
                        fut.set_result(resp)
                elif hdr == PROTO_UPDATE_BOX:
                    await self._dispatch_update(parse_update_box(item))
                elif hdr == PROTO_SESSION_LOST:
                    await self.send_session_hello()
            await self.flush_acks()

    async def stop_listening(self) -> None:
        if self._reader_task is not None:
            self._reader_task.cancel()
            try:
                await self._reader_task
            except asyncio.CancelledError:
                pass
            self._reader_task = None
        for fut in list(self._pending_rpcs.values()):
            if not fut.done():
                fut.cancel()
        self._pending_rpcs.clear()

    async def upload(
        self,
        file,
        url: str,
        token: str,
        chunk_size: int = 4096,
        progress_callback: Optional[Callable[[int, Optional[int]], None]] = None,
    ) -> None:
        """Uploads a file via HTTP PUT (matches `AiohttpSession.upload` contract)."""
        headers = {
            "User-Agent": self.user_agent,
            "content-type": "application/octet-stream",
            "Cookie": f"access_token={token}",
        }
        total_size = file.info.size
        bytes_uploaded = 0

        async def chunk_generator():
            nonlocal bytes_uploaded
            async for chunk in file.read(chunk_size):
                bytes_uploaded += len(chunk)
                if progress_callback:
                    progress_callback(bytes_uploaded, total_size)
                yield chunk

        timeout = aiohttp.ClientTimeout(total=None)
        try:
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.put(
                    url, data=chunk_generator(), headers=headers, proxy=self.proxy
                ) as resp:
                    if resp.status >= 400:
                        text = await resp.text()
                        raise AiobaleError(f"Upload failed with status {resp.status}: {text}")
        except AiobaleError:
            raise
        except Exception as exc:
            raise AiobaleError(f"Upload error: {exc}") from exc

    async def stream_content(
        self,
        url: str,
        chunk_size: int = 65536,
        raise_for_status: bool = True,
    ) -> AsyncGenerator[bytes, None]:
        """Streams remote media bytes via HTTP GET (matches `AiohttpSession.stream_content`)."""
        headers = {"User-Agent": self.user_agent}
        timeout = aiohttp.ClientTimeout(total=None)
        try:
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(
                    url,
                    headers=headers,
                    proxy=self.proxy,
                    raise_for_status=raise_for_status,
                ) as resp:
                    async for chunk in resp.content.iter_chunked(chunk_size):
                        yield chunk
        except Exception as exc:
            raise AiobaleError(f"Download/Stream error: {exc}") from exc

    def start_keepalive(self, interval: float = 20.0) -> asyncio.Task:
        """Starts a background Actor `Ping`/`Pong` keepalive task."""
        if self._keepalive_task is None or self._keepalive_task.done():
            self._keepalive_task = asyncio.create_task(self._keepalive_loop(interval))
        return self._keepalive_task

    async def _keepalive_loop(self, interval: float) -> None:
        while self.connected:
            await asyncio.sleep(interval)
            if not self.connected:
                break
            try:
                await self.ping()
            except Exception:
                break

    async def stop_keepalive(self) -> None:
        if self._keepalive_task is not None:
            self._keepalive_task.cancel()
            try:
                await self._keepalive_task
            except asyncio.CancelledError:
                pass
            self._keepalive_task = None

    async def close(self) -> None:
        self.connected = False
        await self.stop_keepalive()
        await self.stop_listening()
        if self._writer is not None:
            self._writer.close()
            try:
                await self._writer.wait_closed()
            except Exception:
                pass
            self._writer = None
        self._reader = None
