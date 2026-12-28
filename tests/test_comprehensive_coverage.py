import importlib
import pkgutil
import re
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import aiobale.methods as methods_pkg
from aiobale import Client
from aiobale.enums import ChatType
from aiobale.filters.regex import RegexFilter
from aiobale.methods.base import BaleMethod
from aiobale.utils.grpc_post import add_header, clean_grpc
from aiobale.utils.int64 import decode_list
from aiobale.utils.protobuf import ProtoBuf
from aiobale.utils.throttler import backoff_seconds, is_rate_limit_error


def _iter_method_subclasses():
    for _, modname, _ in pkgutil.walk_packages(
        methods_pkg.__path__, prefix=methods_pkg.__name__ + "."
    ):
        module = importlib.import_module(modname)
        for obj in vars(module).values():
            if (
                isinstance(obj, type)
                and issubclass(obj, BaleMethod)
                and obj is not BaleMethod
                and "[" not in obj.__name__
                and obj.__module__ == module.__name__
            ):
                yield obj


def test_all_method_packages_import_and_have_valid_contracts():
    subclasses = list(_iter_method_subclasses())
    assert len(subclasses) >= 100

    for cls in subclasses:
        assert isinstance(getattr(cls, "__service__", None), str) and cls.__service__
        assert isinstance(getattr(cls, "__method__", None), str) and cls.__method__
        assert hasattr(cls, "__returning__")

        aliases = [
            field.alias
            for field in cls.model_fields.values()
            if field.alias is not None
        ]
        assert len(aliases) == len(set(aliases)), f"Duplicate aliases in {cls.__name__}"


@pytest.mark.asyncio
async def test_regex_filter():
    flt = RegexFilter(r"order\s+#(\d+)")
    assert await flt(SimpleNamespace(text="New order #42 confirmed")) is True
    assert await flt(SimpleNamespace(text="No match here")) is False
    assert await flt(SimpleNamespace(text=None)) is False
    assert await flt("order #99") is True

    compiled_flt = RegexFilter(re.compile(r"^/start", re.IGNORECASE))
    assert await compiled_flt("/START now") is True
    assert await compiled_flt("hello /start") is False


def test_grpc_post_framing_and_cleaning():
    payload = b"\x08\x96\x01\x12\x03abc"
    framed = add_header(payload)
    assert framed[:1] == b"\x00"
    assert int.from_bytes(framed[1:5], "big") == len(payload)
    assert clean_grpc(framed) == payload

    with_trailer = framed + b"\x80\x00\x00\x00\x0egrpc-status:0\r\n"
    assert clean_grpc(with_trailer).startswith(payload)


def test_protobuf_and_int64_edge_cases():
    codec = ProtoBuf()
    neg_ids = [-2338773569287687365, -1, 0, 123456789012345]
    raw_ints = codec.encode({"1": neg_ids}, {"1": {"type": "int"}})
    decoded = codec.decode(raw_ints, {"1": {"type": "int"}})
    assert decoded["1"] == neg_ids
    # Packed varints bytes for [1, 2, 150] -> 0x01 0x02 0x96 0x01
    assert decode_list(b"\x01\x02\x96\x01") == [1, 2, 150]
    assert decode_list("01029601") == [1, 2, 150]


@pytest.mark.asyncio
async def test_client_extended_rpc_wrappers():
    client = Client()
    client._ensure_token_exists = AsyncMock()
    mock_req = AsyncMock(return_value={"id": 1, "link": "https://ble.ir/c/1"})
    client.session.post = mock_req
    mock_raw = AsyncMock(return_value=b"")
    client._post_raw_grpc = mock_raw

    await client.generate_call_link(is_public=True, title="Test Call")
    await client.start_call(chat_id=12345, chat_type=ChatType.PRIVATE)
    await client.list_scheduled_tasks(chat_id=12345, chat_type=ChatType.GROUP)
    await client.get_link_summary("https://example.com")
    await client.load_magazine_categories()
    await client.get_top_peers()
    await client.get_bill_menu()
    await client.get_gold_balance()
    await client.get_kifpool_credit()

    assert mock_req.await_count == 8
    assert mock_raw.await_count == 1
    for call in mock_req.await_args_list:
        method = call.kwargs["method"]
        assert isinstance(method, BaleMethod)


@pytest.mark.asyncio
async def test_client_rate_limit_backoff_and_transport():
    assert is_rate_limit_error(RuntimeError("RATE_LIMIT exceeded")) is True
    assert is_rate_limit_error(RuntimeError("TOO_MANY_REQUESTS")) is True
    assert is_rate_limit_error(RuntimeError("normal error")) is False
    assert backoff_seconds(1) == 1.0
    assert backoff_seconds(3) == 4.0

    android_client = Client(transport="android")
    from aiobale.client.session import ActorTcpSession
    assert isinstance(android_client.session, ActorTcpSession)
    assert android_client.session.is_closed() is True
    assert android_client.session.running is False

    assert len(Client.ANDROID_ENDPOINTS) >= 4

    client = Client(rate_limit=0.01, auto_backoff=True)
    client._ensure_token_exists = AsyncMock()
    calls = 0

    async def flaky_post(**kwargs):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise RuntimeError("RATE_LIMIT_EXCEEDED")
        return {"ok": True}

    client.session.post = flaky_post
    res = await client.get_bill_menu()
    assert res == {"ok": True}
    assert calls == 2


@pytest.mark.asyncio
async def test_client_reply_naturally_lifecycle():
    client = Client()
    client.seen_chat = AsyncMock()
    client.start_typing = AsyncMock()
    client.stop_typing = AsyncMock()
    client.send_message = AsyncMock(return_value={"id": 42})

    msg = SimpleNamespace(chat_id=999, chat_type=ChatType.PRIVATE, date=1700000000)
    res = await client.reply_naturally(msg, "سلام!", typing_delay=0.0, mark_read=True)

    assert res == {"id": 42}
    client.seen_chat.assert_awaited_once()
    client.start_typing.assert_awaited_once()
    client.stop_typing.assert_awaited_once()
    client.send_message.assert_awaited_once()


@pytest.mark.asyncio
async def test_client_group_call_session_leaves_on_exit():
    client = Client()
    client.join_group_call = AsyncMock(return_value={"ws_url": "wss://call.bale.ai", "token": "t"})
    client.get_call_state = AsyncMock(return_value={"active": True})
    client.leave_group_call = AsyncMock(return_value=SimpleNamespace(ok=True))

    async with client.group_call_session(777, name="Test", poll_interval=None) as info:
        assert info["ws_url"] == "wss://call.bale.ai"

    client.join_group_call.assert_awaited_once_with(call_id=777, name="Test")
    client.leave_group_call.assert_awaited_once_with(call_id=777, end=False)


def test_actor_tcp_frame_roundtrip_and_crc():
    from aiobale.client.session import pack_actor_frame, unpack_actor_frame

    raw = pack_actor_frame(package_index=3, header=0x01, body=b"\x00\x00\x00\x00\x07\x5b\xcd\x15")
    frame = unpack_actor_frame(raw)
    assert frame.package_index == 3
    assert frame.header == 0x01
    assert frame.body == b"\x00\x00\x00\x00\x07\x5b\xcd\x15"
    assert frame.verify_crc() is True

    corrupted = raw[:-1] + bytes([raw[-1] ^ 0xFF])
    bad_frame = unpack_actor_frame(corrupted)
    assert bad_frame.verify_crc() is False


def test_actor_proto_package_and_start_auth_parsing():
    from aiobale.client.session import (
        ANDROID_KEY_ID,
        build_request_dh,
        pack_proto_package,
        parse_start_auth_response,
        prf_sha256,
        unpack_proto_package,
    )

    inner = b"\xe1" + b"\x01" * 8 + b"\x01" + ANDROID_KEY_ID + b"\x20" + b"\xaa" * 32
    pkg = pack_proto_package(inner, auth_id=0, session_id=0, message_id=0)
    aid, sid, mid, payload = unpack_proto_package(pkg)
    assert (aid, sid, mid) == (0, 0, 0)
    res = parse_start_auth_response(payload)
    assert res.random_id == b"\x01" * 8
    assert res.key_ids == [ANDROID_KEY_ID]
    assert res.server_nonce == b"\xaa" * 32

    dh = build_request_dh(b"\x01" * 8, ANDROID_KEY_ID, b"\xbb" * 32, b"\xcc" * 32)
    assert dh[0] == 0xEA
    assert len(dh) == 83

    from aiobale.client.session import parse_do_dh_response

    do_dh_raw = b"\xe7" + b"\x01" * 8 + b"\x80\x02" + b"\xdd" * 256 + b"\x40" + b"\xee" * 64
    dh_res = parse_do_dh_response(do_dh_raw)
    assert dh_res.random_id == b"\x01" * 8
    assert len(dh_res.verify) == 256
    assert len(dh_res.verify_sign) == 64

    derived = prf_sha256(b"secret", "master secret", b"nonce", 64)
    assert len(derived) == 64


def test_actor_keys_and_cbc_hmac_box_roundtrip():
    from aiobale.client.session import (
        ActorKeys,
        bale_prf,
        cbc_hmac_decrypt,
        cbc_hmac_encrypt,
        pack_encrypted_cbc,
        unpack_encrypted_cbc,
    )

    master = bale_prf(b"p" * 32, "master secret", b"n" * 64, 256)
    keys = ActorKeys.from_master_secret(master)
    assert len(keys.client_key) == 32
    assert len(keys.server_mac_key) == 32
    assert keys.auth_id != 0

    hdr = b"\x00" * 8
    iv = b"\x11" * 16
    ct = cbc_hmac_encrypt(keys.client_key, keys.client_mac_key, hdr, iv, b"hello actor")
    pkg = pack_encrypted_cbc(iv, ct)
    u_iv, u_ct = unpack_encrypted_cbc(pkg)
    assert u_iv == iv
    assert cbc_hmac_decrypt(keys.client_key, keys.client_mac_key, hdr, u_iv, u_ct) == b"hello actor"


def test_actor_proto_rpc_box_and_response_box():
    import gzip
    import struct
    from aiobale.client.session import (
        PROTO_RPC_HEADER,
        build_proto_rpc_box,
        encode_bser_bytes,
        parse_response_box,
    )
    from aiobale.client.session.actor_tcp import _encode_varint

    box = build_proto_rpc_box("/bale.auth.v1.Auth/StartPhoneAuth", b"\x08\x01")
    assert box[0] == 0x03  # RequestBox
    assert b"/bale.auth.v1.Auth/StartPhoneAuth" in box
    assert struct.pack(">I", PROTO_RPC_HEADER) in box

    from aiobale.client.session.actor_tcp import encode_android_metadata
    meta = encode_android_metadata(123456)
    assert b"app_version" in meta and b"sdk_version" in meta and b"Android" in meta
    box_with_meta = build_proto_rpc_box("/bale.auth.v1.Auth/StartPhoneAuth", b"\x08\x01", metadata=meta)
    assert b"app_version" in box_with_meta and len(box_with_meta) > len(box)

    # Simulate gzipped RpcError from live Bale Android server
    err_inner = (
        b"\x02"
        + struct.pack(">I", 3)
        + _encode_varint(20)
        + b"PHONE_NUMBER_INVALID"
        + _encode_varint(5)
        + b"error"
        + b"\x00"
        + b"\x00"
        + b"\x00"
    )
    gz_err = gzip.compress(err_inner)
    resp_box = b"\x04" + struct.pack(">Q", 42) + _encode_varint(len(gz_err)) + gz_err
    parsed = parse_response_box(resp_box)
    assert parsed.request_message_id == 42
    assert parsed.is_ok is False
    assert parsed.code_or_header == 3
    assert parsed.error_tag == "PHONE_NUMBER_INVALID"
    assert parsed.can_try_again is False

    # Simulate plain RpcOk
    ok_inner = b"\x01" + struct.pack(">I", 63639) + _encode_varint(3) + b"abc"
    ok_box = b"\x04" + struct.pack(">Q", 7) + _encode_varint(len(ok_inner)) + ok_inner
    parsed_ok = parse_response_box(ok_box)
    assert parsed_ok.request_message_id == 7
    assert parsed_ok.is_ok is True
    assert parsed_ok.code_or_header == 63639
    assert parsed_ok.data == b"abc"

    # encode_bser_bytes sanity
    assert encode_bser_bytes(1, b"hi") == b"\x0a\x02hi"


@pytest.mark.asyncio
async def test_actor_container_updatebox_make_request_and_keepalive():
    import struct
    from pydantic import BaseModel
    from aiobale.exceptions import BaleError
    from aiobale.client.session import (
        ActorKeys,
        ActorRpcResponse,
        ActorTcpSession,
        parse_update_box,
        unpack_container,
    )
    from aiobale.client.session.actor_tcp import _encode_varint

    # UpdateBox + Container roundtrip
    upd_box = b"\x05" + _encode_varint(4) + b"upd1"
    assert parse_update_box(upd_box) == b"upd1"

    resp_ok_inner = b"\x01" + struct.pack(">I", 63639) + _encode_varint(2) + b"\x08\x07"
    resp_box = b"\x04" + struct.pack(">Q", 1) + _encode_varint(len(resp_ok_inner)) + resp_ok_inner
    container = (
        b"\x0a"
        + _encode_varint(2)
        + struct.pack(">Q", 10)
        + _encode_varint(len(upd_box))
        + upd_box
        + struct.pack(">Q", 11)
        + _encode_varint(len(resp_box))
        + resp_box
    )
    items = unpack_container(container)
    assert len(items) == 2
    assert items[0] == (10, upd_box)
    assert items[1] == (11, resp_box)

    # call_proto_rpc unpacks Container, invokes update callback, and matches ResponseBox
    sess = ActorTcpSession()
    sess.keys = ActorKeys.from_master_secret(b"\x01" * 256)
    sess.connected = True
    got_updates = []
    sess.set_update_callback(lambda data: got_updates.append(data))
    sess.send_encrypted_message = AsyncMock(return_value=1)
    sess.recv_encrypted_message = AsyncMock(return_value=(99, container))
    rpc_resp = await sess.call_proto_rpc("/bale.v1.Test/Echo", b"")
    assert rpc_resp.is_ok is True
    assert rpc_resp.data == b"\x08\x07"
    assert got_updates == [b"upd1"]
    assert 99 in sess._received_msg_ids

    # make_request validates RpcOk into returning model and raises BaleError on RpcError
    class DummyResp(BaseModel):
        value: int = 0

    class DummyMethod(BaleMethod[DummyResp]):
        __service__ = "bale.v1.Test"
        __method__ = "Echo"
        __returning__ = DummyResp

    sess.call_proto_rpc = AsyncMock(
        return_value=ActorRpcResponse(request_message_id=2, is_ok=True, code_or_header=63639, data=b"")
    )
    sess.decoder = lambda _b: {"1": {"value": 42}}
    res = await sess.make_request(DummyMethod())
    assert isinstance(res, DummyResp) and res.value == 42

    sess.call_proto_rpc = AsyncMock(
        return_value=ActorRpcResponse(
            request_message_id=3,
            is_ok=False,
            code_or_header=3,
            error_tag="INVALID",
            error_message="bad request",
        )
    )
    with pytest.raises(BaleError):
        await sess.make_request(DummyMethod())

    # Keepalive start/stop lifecycle
    sess.ping = AsyncMock(return_value=b"pong")
    task = sess.start_keepalive(interval=10.0)
    assert not task.done()
    await sess.close()
    assert task.cancelled() or task.done()


@pytest.mark.asyncio
async def test_actor_persistence_ack_listener_and_android_defaults(tmp_path):
    import asyncio
    import struct
    from aiobale.client.session import ActorKeys, ActorTcpSession
    from aiobale.client.session.actor_tcp import PROTO_REQUEST_ACK, _encode_varint

    # 1. save_session / load_session roundtrip
    sess = ActorTcpSession(
        app_version=200001,
        sdk_version=35,
        os_type="Android",
        os_version="15",
    )
    sess.keys = ActorKeys.from_master_secret(b"\x07" * 256)
    sess.session_id = 999888777
    session_path = tmp_path / "android_session.json"
    sess.save_session(session_path)

    loaded = ActorTcpSession.load_session(session_path)
    assert loaded.keys is not None
    assert loaded.keys.auth_id == sess.keys.auth_id
    assert loaded.keys.master_secret == sess.keys.master_secret
    assert loaded.session_id == 999888777
    assert loaded.app_version == 200001
    assert loaded.sdk_version == 35
    assert loaded.os_version == "15"

    # 2. send_message_ack / flush_acks use gni (0x09 + >Q)
    sent_payloads = []

    async def fake_send(payload, message_id=None):
        sent_payloads.append((message_id, payload))
        return 1

    loaded.connected = True
    loaded.send_encrypted_message = fake_send
    loaded._pending_ack_ids.append(55)
    flushed = await loaded.flush_acks()
    assert flushed == 1
    assert sent_payloads[0][1] == bytes([PROTO_REQUEST_ACK]) + struct.pack(">Q", 55)

    # 3. start_listening multiplexes ResponseBox + dispatches UpdateBox
    updates = []
    loaded.set_update_callback(lambda b: updates.append(b))
    queue = asyncio.Queue()

    async def fake_recv():
        return await queue.get()

    loaded.recv_encrypted_message = fake_recv
    listener = loaded.start_listening()
    await queue.put((10, b"\x05" + _encode_varint(3) + b"hey"))

    ok_inner = b"\x01" + struct.pack(">I", 63640) + _encode_varint(2) + b"ok"
    resp_box = b"\x04" + struct.pack(">Q", loaded._next_msg_id) + _encode_varint(len(ok_inner)) + ok_inner
    await queue.put((11, resp_box))

    rpc_resp = await loaded.call_proto_rpc("/bale.v1.Test/Ping", b"")
    assert rpc_resp.is_ok is True
    assert rpc_resp.code_or_header == 63640
    assert rpc_resp.data == b"ok"
    assert updates == [b"hey"]

    await loaded.close()
    assert listener.cancelled() or listener.done()

    # 4. Client(transport="android").start_phone_auth defaults to app_id=1 + Android title
    android_client = Client(transport="android")
    captured = {}

    async def fake_post(call):
        captured["app_id"] = call.app_id
        captured["device_title"] = call.device_title
        return "phone auth limit exceeded"

    android_client.session.post = fake_post
    await android_client.start_phone_auth(989100000000)
    assert captured["app_id"] == 1
    assert "Android" in captured["device_title"]

    # 5. Media helpers exist with expected signatures
    assert callable(android_client.session.upload)
    assert callable(android_client.session.stream_content)


@pytest.mark.asyncio
async def test_actor_endpoint_fallback_cert_pin_and_client_start(tmp_path):
    import asyncio
    import hashlib
    import ssl
    import struct
    from unittest.mock import patch
    from aiobale.client.session import ActorKeys, ActorTcpSession
    from aiobale.client.session.actor_tcp import HEADER_HANDSHAKE_RESPONSE, pack_actor_frame

    # 1. Cert pin verification
    sess = ActorTcpSession(pinned_cert_sha256="ab" * 32)
    sess.peer_cert_sha256 = "ab" * 32
    sess._verify_cert_pin()  # matches
    sess.peer_cert_sha256 = "cd" * 32
    with pytest.raises(ssl.SSLError):
        sess._verify_cert_pin()

    # 2. Endpoint fallback switches to second endpoint when first fails
    attempts = []

    class DummySSLObj:
        def getpeercert(self, binary_form=False):
            return b"fake-cert"

    class DummyWriter:
        def get_extra_info(self, name):
            return DummySSLObj() if name == "ssl_object" else None

        def write(self, data):
            self.last = data

        async def drain(self):
            pass

        def close(self):
            pass

        async def wait_closed(self):
            pass

    class DummyReader:
        def __init__(self, writer):
            self.writer = writer
            self._buf = None

        async def readexactly(self, n):
            if self._buf is None:
                # Extract rnd from HandshakeRequest body (skip 9-byte header + 3 ver + 4 len)
                rnd = self.writer.last[16:48]
                hs_body = bytes([7, 7, 0]) + hashlib.sha256(rnd).digest() + struct.pack(">Q", 123456)
                self._buf = pack_actor_frame(0, HEADER_HANDSHAKE_RESPONSE, hs_body)
            out, self._buf = self._buf[:n], self._buf[n:]
            return out

    async def fake_open_connection(target, port, ssl=None, server_hostname=None):
        attempts.append((server_hostname, port, target))
        if len(attempts) == 1:
            raise OSError("network unreachable")
        w = DummyWriter()
        return DummyReader(w), w

    fb = ActorTcpSession(
        host="bad.example",
        ip="1.1.1.1",
        port=443,
        endpoints=[("good.example", 443, "2.2.2.2")],
        pinned_cert_sha256=hashlib.sha256(b"fake-cert").hexdigest(),
    )
    with patch("asyncio.open_connection", side_effect=fake_open_connection):
        ver = await fb.connect()
    assert ver == (7, 7, 0)
    assert attempts == [("bad.example", 443, "1.1.1.1"), ("good.example", 443, "2.2.2.2")]
    assert fb.host == "good.example" and fb.ip == "2.2.2.2"
    await fb.close()

    # 3. Client(transport="android", session_file=...) auto-loads existing session
    sf = tmp_path / "android_auto.json"
    seed = ActorTcpSession()
    seed.keys = ActorKeys.from_master_secret(b"\x09" * 256)
    seed.session_id = 424242
    seed.save_session(sf)

    c_loaded = Client(transport="android", session_file=str(sf))
    assert isinstance(c_loaded.session, ActorTcpSession)
    assert c_loaded.session.keys is not None
    assert c_loaded.session.session_id == 424242

    # 4. Client.start() wires ensure_encrypted_session + save_session + keepalive + listening
    c_loaded.session.ensure_encrypted_session = AsyncMock(return_value=(1, 1))
    c_loaded.session.save_session = lambda p: p
    c_loaded.session.start_keepalive = lambda: None
    dummy_task = asyncio.create_task(asyncio.sleep(0))
    c_loaded.session.start_listening = lambda: dummy_task
    await c_loaded.start(run_in_background=True, signal_handling=False)
    assert c_loaded.session.ensure_encrypted_session.await_count == 1
    await dummy_task


def test_encode_schedule_text_task_wire_format():
    from aiobale.methods.scheduler import encode_schedule_text_task
    from aiobale.utils.protobuf import _parse_protobuf_fields

    raw = encode_schedule_text_task(
        peer_type=2,
        peer_id=1229019153,
        text="hello bale",
        scheduled_at_seconds=1797816600,
        access_hash=0,
        random_id=123456789012345,
    )
    top = dict((f, v) for f, _wt, v in _parse_protobuf_fields(raw))
    assert set(top.keys()) == {1, 2, 3}
    # TaskPayload(1) -> TaskSendMessage(1) -> RequestSendMessage
    tp = dict((f, v) for f, _wt, v in _parse_protobuf_fields(top[3]))
    tsm = dict((f, v) for f, _wt, v in _parse_protobuf_fields(tp[1]))
    req = dict((f, v) for f, _wt, v in _parse_protobuf_fields(tsm[1]))
    assert set(req.keys()) == {1, 2, 3, 6}
    # RequestSendMessage.content(3) -> TextMessage(15) -> text(1)
    content = dict((f, v) for f, _wt, v in _parse_protobuf_fields(req[3]))
    assert 15 in content
    txt = dict((f, v) for f, _wt, v in _parse_protobuf_fields(content[15]))
    assert txt[1] == b"hello bale"


def test_parse_proto_update_and_unwrap_response_proto():
    import struct
    from aiobale.client.session import parse_proto_update, unwrap_response_proto
    from aiobale.client.session.actor_tcp import PROTO_UPDATE_HEADER, _encode_varint

    # Real Android UpdateBox body format: 4B BE header (12578) + varint(len) + proto bytes
    inner_proto = b"\x0a\x03abc"
    raw_upd = struct.pack(">I", PROTO_UPDATE_HEADER) + _encode_varint(len(inner_proto)) + inner_proto
    hdr, proto_bytes = parse_proto_update(raw_upd)
    assert hdr == 12578
    assert proto_bytes == inner_proto

    # Real Android ResponseProto format (captured live on ScheduleTask): 0a0a088380c894938bed96111200
    resp_proto = bytes.fromhex("0a0a088380c894938bed96111200")
    unwrapped = unwrap_response_proto(resp_proto)
    assert unwrapped == bytes.fromhex("088380c894938bed9611")


def test_story_reaction_and_reactions_validators():
    from aiobale.types.story import ChannelStoryItem, StoryItem

    s = StoryItem.model_validate({"1": "st1", "2": 100, "3": {"1": "view"}, "12": {"1": 1}})
    assert s.reaction == "view"
    assert s.reactions == []

    cs = ChannelStoryItem.model_validate({"1": "cs1", "2": 100, "3": {"1": "view"}, "11": {"1": "👍", "2": 3}})
    assert cs.reaction == "view"
    assert len(cs.reactions) == 1 and cs.reactions[0].reaction == "👍" and cs.reactions[0].count == 3


@pytest.mark.asyncio
async def test_unique_per_session_device_hash(tmp_path):
    import uuid
    from aiobale.client.session import ActorKeys, ActorTcpSession

    old_hardcoded = "ce5ced83-a9ab-47fa-80c8-ed425eeb2ace"
    seen = []

    async def capture(call):
        seen.append(call.device_hash)
        return "phone auth limit exceeded"

    c1 = Client()
    c1.session.post = capture
    await c1.start_phone_auth(989100000001)
    await c1.start_phone_auth(989100000001)

    c2 = Client()
    c2.session.post = capture
    await c2.start_phone_auth(989100000002)

    assert seen[0] == seen[1]  # stable within the same client instance
    assert seen[0] != seen[2]  # distinct across different client instances
    for h in seen:
        assert h != old_hardcoded
        assert uuid.UUID(h).version == 4

    # ActorTcpSession persists and restores its own device_hash
    s = ActorTcpSession()
    s.keys = ActorKeys.from_master_secret(b"\x05" * 256)
    sf = tmp_path / "dh_sess.json"
    s.save_session(sf)
    loaded = ActorTcpSession.load_session(sf)
    assert loaded.device_hash == s.device_hash
    assert loaded.device_hash != old_hardcoded


@pytest.mark.asyncio
async def test_dynamic_device_title_web_meta_and_android_persistence(tmp_path):
    import aiobale
    from aiobale.client.session import ActorKeys, ActorTcpSession, AiohttpSession
    from aiobale.client.session.base import derive_web_device_title

    assert aiobale.__version__ == "0.6.3"

    # Web device_title & _get_meta derive from custom user_agent
    ff_ua = "Mozilla/5.0 (X11; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0"
    assert derive_web_device_title(ff_ua) == "Firefox_135.0, Linux"
    mac_ua = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/140.0.0.0 Safari/537.36"
    assert derive_web_device_title(mac_ua) == "Chrome_140.0.0.0, macOS"

    web_session = AiohttpSession(user_agent=ff_ua, app_version="200001", os_type="2")
    meta = web_session._get_meta()
    assert meta["browser_version"] == "135.0"
    assert meta["mt_browser_version"] == "135.0"
    assert meta["app_version"] == "200001"
    assert meta["os_type"] == "2"

    captured = {}

    async def cap_web(call):
        captured["web_title"] = call.device_title
        return "phone auth limit exceeded"

    web_client = Client(session=web_session)
    web_client.session.post = cap_web
    await web_client.start_phone_auth(989100000003)
    assert captured["web_title"] == "Firefox_135.0, Linux"

    # Android user_agent forwarded from Client and persisted with device_model
    custom_ua = "Bale-Android/15 (Custom)"
    ac = Client(transport="android", user_agent=custom_ua)
    assert ac.session.user_agent == custom_ua
    ac.session.device_model = "Pixel 8"
    ac.session.os_version = "15"
    ac.session.keys = ActorKeys.from_master_secret(b"\x07" * 256)
    sf = tmp_path / "android_meta.json"
    ac.session.save_session(sf)

    reloaded = ActorTcpSession.load_session(sf)
    assert reloaded.user_agent == custom_ua
    assert reloaded.device_model == "Pixel 8"
    assert reloaded.os_version == "15"

    async def cap_android(call):
        captured["android_title"] = call.device_title
        return "phone auth limit exceeded"

    ac2 = Client(transport="android", session=reloaded)
    ac2.session.post = cap_android
    await ac2.start_phone_auth(989100000004)
    assert captured["android_title"] == "Pixel 8, Android 15"
    await web_session.close()


def test_message_reactions_omitted_date_defaults_to_zero():
    from aiobale.types.responses.messages_reactions import ReactionsResponse

    parsed = ReactionsResponse.model_validate(
        {"1": {"1": 6596247892923910, "3": {"1": b"\xab\xd0\xca\xf4\x04", "2": "👍", "3": {"1": 1}}}}
    )
    assert len(parsed.messages) == 1
    assert parsed.messages[0].id == 6596247892923910
    assert parsed.messages[0].date == 0
    assert parsed.messages[0].reactions[0].emojy == "👍"


def test_import_web_client_without_cryptography():
    import subprocess
    import sys

    code = (
        "import sys; "
        "sys.modules['cryptography'] = None; "
        "from aiobale import Client; "
        "from aiobale.client.session.actor_tcp import cbc_hmac_encrypt; "
        "c = Client(token='dummy'); "
        "assert c.transport == 'web'; "
        "\ntry:\n"
        "    cbc_hmac_encrypt(b'0'*16, b'0'*32, b'h', b'0'*16, b'x')\n"
        "    raise AssertionError('Expected ImportError')\n"
        "except ImportError as e:\n"
        "    assert 'aiobale-py[android]' in str(e)\n"
    )
    res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
