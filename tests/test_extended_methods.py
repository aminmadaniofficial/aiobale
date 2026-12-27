import inspect
import pytest

import aiobale.methods as methods_pkg
from aiobale.client.session import AiohttpSession
from aiobale.enums import Services
from aiobale.methods.base import BaleMethod


def test_app_version_updated():
    session = AiohttpSession()
    meta = session._get_meta()
    assert meta["app_version"] == "193962"
    assert meta["mt_app_version"] == "193962"


def test_services_enum_coverage():
    expected = {
        "bale.messaging.v2.Messaging",
        "bale.auth.v1.Auth",
        "bale.users.v1.Users",
        "bale.presence.v1.Presence",
        "bale.groups.v1.Groups",
        "ai.bale.server.Files",
        "bale.abacus.v1.Abacus",
        "bale.search.v1.Search",
        "bale.poll.v1.Poll",
        "bale.shared_media.v1.SharedMediaService",
        "bale.schedule.v1.Scheduler",
        "bale.maviz.v1.MavizStream",
        "bale.tldr.v1.TLDR",
        "bale.top_peer.v1.TopPeer",
        "bale.v1.Images",
        "bale.ketf.v1.Ketf",
        "bale.ramz.v1.Ramz",
        "bale.wallet.v1.Wallet",
        "bale.bank.v1.Bank",
        "bale.advertisement.v1.Advertisement",
        "ai.bale.pushak.Push",
    }
    actual = {s.value for s in Services}
    assert expected.issubset(actual)
    assert len(actual) >= 62


def test_all_exported_methods_have_valid_metadata_and_build_payload():
    session = AiohttpSession()
    checked = 0
    for name in methods_pkg.__all__:
        obj = getattr(methods_pkg, name)
        if inspect.isclass(obj) and issubclass(obj, BaleMethod) and obj is not BaleMethod:
            # Skip methods that have required fields without defaults (original core methods)
            required = [
                fname
                for fname, finfo in obj.model_fields.items()
                if finfo.is_required()
            ]
            if not required:
                inst = obj()
                assert isinstance(inst.__service__, str) and "." in inst.__service__
                assert isinstance(inst.__method__, str) and len(inst.__method__) > 0
                payload = session.build_payload(inst, request_id=1)
                assert isinstance(payload, (bytes, bytearray)) and len(payload) > 0
                checked += 1
    assert checked >= 640


def test_key_new_methods_protobuf_aliases():
    session = AiohttpSession()

    topic = methods_pkg.CreateTopic(title="General", rid=12345, emoji="💬")
    assert topic.__service__ == Services.MESSAGING.value
    assert topic.__method__ == "CreateTopic"
    dumped = topic.model_dump(by_alias=True, exclude_none=True)
    assert dumped == {"2": "General", "3": 12345, "4": "💬"}
    assert isinstance(session.build_payload(topic, 1), (bytes, bytearray))

    vote = methods_pkg.Vote(poll_id=99, is_retract=False, vote_at=1000, option_ids=[1, 2])
    assert vote.__service__ == Services.POLL.value
    assert vote.model_dump(by_alias=True, exclude_none=True) == {
        "1": 99,
        "2": False,
        "3": 1000,
        "4": [1, 2],
    }

    tldr = methods_pkg.GetLinkPreview(url="https://bale.ai")
    assert tldr.__service__ == Services.TLDR.value
    assert tldr.__method__ == "GetLinkPreview"

    search = methods_pkg.SearchDialog(query={"text": "test"})
    assert search.__service__ == Services.SEARCH.value
    assert search.__method__ == "SearchDialog"

    folder = methods_pkg.CreateFolder(name="Work", peers=[{"1": 1, "2": 100}])
    assert folder.model_dump(by_alias=True, exclude_none=True) == {
        "1": "Work",
        "2": [{"1": 1, "2": 100}],
    }

    reorder = methods_pkg.ReorderFolders(folder_ids=[3, 1, 2])
    assert reorder.model_dump(by_alias=True, exclude_none=True) == {"1": [3, 1, 2]}


def test_user_agent_matches_browser_version():
    from aiobale.client.session.aiohttp import DEFAULT_USER_AGENT

    session = AiohttpSession()
    meta = session._get_meta()
    assert f"Chrome/{meta['browser_version']}" in DEFAULT_USER_AGENT


@pytest.mark.asyncio
async def test_send_bytes_cleans_up_pending_request_on_timeout():
    class _DummyWS:
        async def send_bytes(self, data: bytes) -> None:
            return None

    session = AiohttpSession(timeout=0.01)
    session.ws = _DummyWS()
    with pytest.raises(RuntimeError, match="WebSocket is not responding"):
        await session.send_bytes(b"\x01\x02", future_key="ping_999", timeout=0.01)
    assert "ping_999" not in session._pending_requests


@pytest.mark.asyncio
async def test_client_new_helper_methods():
    from unittest.mock import AsyncMock
    from aiobale import Client
    from aiobale.types.responses import DefaultResponse

    client = Client(token="dummy_token")
    client.session._running = True
    client.session.make_request = AsyncMock(return_value=DefaultResponse(seq=1, date=100))
    client.session.post = AsyncMock(return_value=DefaultResponse(seq=1, date=100))

    res1 = await client.load_folders(include_muted_unread_peers=True)
    assert isinstance(res1, DefaultResponse)
    res2 = await client.create_folder("Dev")
    assert isinstance(res2, DefaultResponse)
    res3 = await client.create_topic(ex_peer={"1": 2, "2": 42}, title="News", emoji="📰")
    assert isinstance(res3, DefaultResponse)
    res4 = await client.get_link_preview("https://bale.ai")
    assert isinstance(res4, DefaultResponse)
    res5 = await client.load_avatars(12345)
    assert isinstance(res5, DefaultResponse)
    assert client.session.make_request.await_count == 4
    assert client.session.post.await_count == 1


def test_inline_keyboard_button_handles_empty_dict_wrappers():
    from aiobale.types.inline_keyboard import InlineKeyboardButton

    btn = InlineKeyboardButton.model_validate(
        {"1": "Click", "2": {}, "3": {"1": "cb_data"}, "9": {}}
    )
    assert btn.text == "Click"
    assert btn.url is None
    assert btn.callback_data == "cb_data"
    assert btn.copy_text is None


@pytest.mark.asyncio
async def test_send_message_falls_back_to_bot_expeer_on_invalid_argument():
    from unittest.mock import AsyncMock, MagicMock
    from aiobale import Client
    from aiobale.enums import ChatType
    from aiobale.exceptions import BaleError

    client = Client(token="dummy_token")
    client.session._running = True

    sent_chats = []

    async def fake_make_request(method, timeout=None):
        sent_chats.append(method.chat.type)
        if len(sent_chats) == 1:
            raise BaleError("InvalidArgument", 3)
        return MagicMock(message="ok")

    client.session.make_request = AsyncMock(side_effect=fake_make_request)
    await client.send_message(text="hello bot", chat_id=999, chat_type=ChatType.PRIVATE)
    assert sent_chats == [ChatType.PRIVATE, ChatType.BOT]
