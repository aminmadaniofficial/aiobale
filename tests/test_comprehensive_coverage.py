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

    await client.generate_call_link(is_public=True, title="Test Call")
    await client.start_call(chat_id=12345, chat_type=ChatType.PRIVATE)
    await client.list_scheduled_tasks(chat_id=12345, chat_type=ChatType.GROUP)
    await client.get_link_summary("https://example.com")
    await client.load_magazine_categories()
    await client.get_top_peers()
    await client.get_bill_menu()
    await client.get_gold_balance()
    await client.get_kifpool_credit()

    assert mock_req.await_count == 9
    for call in mock_req.await_args_list:
        method = call.kwargs["method"]
        assert isinstance(method, BaleMethod)
