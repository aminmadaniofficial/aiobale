from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ArchiveDialogs(BaleMethod):
    """RPC method `ArchiveDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "ArchiveDialogs"
    __returning__ = BaleObject

    ex_peers: Optional[List[Any]] = Field(None, alias="1")

class ClearTopic(BaleMethod):
    """RPC method `ClearTopic` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "ClearTopic"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_id: Optional[Any] = Field(None, alias="2")

class CreateFolder(BaleMethod):
    """RPC method `CreateFolder` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "CreateFolder"
    __returning__ = BaleObject

    name: Optional[str] = Field(None, alias="1")
    peers: Optional[List[Any]] = Field(None, alias="2")

class CreateReservedFolder(BaleMethod):
    """RPC method `CreateReservedFolder` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "CreateReservedFolder"
    __returning__ = BaleObject

    folder_id: Optional[int] = Field(None, alias="1")

class CreateThread(BaleMethod):
    """RPC method `CreateThread` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "CreateThread"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    date: Optional[int] = Field(None, alias="2")
    random_id: Optional[int] = Field(None, alias="3")
    title: Optional[str] = Field(None, alias="4")

class CreateTopic(BaleMethod):
    """RPC method `CreateTopic` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "CreateTopic"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    title: Optional[str] = Field(None, alias="2")
    rid: Optional[int] = Field(None, alias="3")
    emoji: Optional[str] = Field(None, alias="4")

class DeleteFolder(BaleMethod):
    """RPC method `DeleteFolder` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "DeleteFolder"
    __returning__ = BaleObject

    folder_id: Optional[int] = Field(None, alias="1")

class DeleteTopic(BaleMethod):
    """RPC method `DeleteTopic` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "DeleteTopic"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_id: Optional[Any] = Field(None, alias="2")

class EditFolder(BaleMethod):
    """RPC method `EditFolder` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "EditFolder"
    __returning__ = BaleObject

    folder_id: Optional[int] = Field(None, alias="1")
    name: Optional[str] = Field(None, alias="2")
    added_peers: Optional[List[Any]] = Field(None, alias="3")
    deleted_peers: Optional[List[Any]] = Field(None, alias="4")

class EditTopic(BaleMethod):
    """RPC method `EditTopic` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "EditTopic"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_id: Optional[Any] = Field(None, alias="2")
    title: Optional[str] = Field(None, alias="3")
    emoji: Optional[str] = Field(None, alias="4")
    state: Optional[int] = Field(None, alias="5")
    rid: Optional[int] = Field(None, alias="7")

class FetchProtectedMessage(BaleMethod):
    """RPC method `FetchProtectedMessage` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "FetchProtectedMessage"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")

class GetDiscussionMessage(BaleMethod):
    """RPC method `GetDiscussionMessage` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "GetDiscussionMessage"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")

class GetMessagesRepliesInfo(BaleMethod):
    """RPC method `GetMessagesRepliesInfo` on service `Services.MESSAGING`.

    Live-verified wire shapes:
      - `peer`: `OutPeer` dict `{"1": peer_type, "2": peer_id, "3": access_hash}`
      - `mids`: list of `MessageId` dicts `[{"1": message_id, "2": date_ms}]`
    """

    __service__ = Services.MESSAGING.value
    __method__ = "GetMessagesRepliesInfo"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    mids: Optional[List[Any]] = Field(None, alias="2")

class GetTopicByID(BaleMethod):
    """RPC method `GetTopicByID` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "GetTopicByID"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_id: Optional[Any] = Field(None, alias="2")

class GetTopics(BaleMethod):
    """RPC method `GetTopics` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "GetTopics"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    min_date: Optional[int] = Field(None, alias="2")
    limit: Optional[int] = Field(None, alias="3")

class LoadFolderDialogs(BaleMethod):
    """RPC method `LoadFolderDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadFolderDialogs"
    __returning__ = BaleObject

    min_date: Optional[int] = Field(None, alias="1")
    limit: Optional[int] = Field(None, alias="2")
    folder_id: Optional[int] = Field(None, alias="3")
    archive_filter: Optional[int] = Field(None, alias="4")

class LoadFolders(BaleMethod):
    """RPC method `LoadFolders` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadFolders"
    __returning__ = BaleObject

    include_muted_unread_peers: Optional[bool] = Field(None, alias="1")
    is_new_user: Optional[bool] = Field(None, alias="2")

class LoadGroupedDialogs(BaleMethod):
    """RPC method `LoadGroupedDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadGroupedDialogs"
    __returning__ = BaleObject

    optimizations: Optional[List[int]] = Field(None, alias="1")
    archive_filter: Optional[int] = Field(None, alias="2")

class LoadPeerDialogs(BaleMethod):
    """RPC method `LoadPeerDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadPeerDialogs"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")

class LoadPeers(BaleMethod):
    """RPC method `LoadPeers` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadPeers"
    __returning__ = BaleObject

class LoadPinnedDialogs(BaleMethod):
    """RPC method `LoadPinnedDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadPinnedDialogs"
    __returning__ = BaleObject

    folder_id: Optional[int] = Field(None, alias="1")

class LoadReplies(BaleMethod):
    """RPC method `LoadReplies` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "LoadReplies"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    thread_id: Optional[Any] = Field(None, alias="2")
    date: Optional[int] = Field(None, alias="3")
    load_mode: Optional[int] = Field(None, alias="4")
    limit: Optional[int] = Field(None, alias="5")

class MarkDialogsAsRead(BaleMethod):
    """RPC method `MarkDialogsAsRead` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "MarkDialogsAsRead"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")

class MarkDialogsAsUnread(BaleMethod):
    """RPC method `MarkDialogsAsUnread` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "MarkDialogsAsUnread"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")

class MentionRead(BaleMethod):
    """RPC method `MentionRead` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "MentionRead"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")
    topic_id: Optional[Any] = Field(None, alias="4")

class MessageReceived(BaleMethod):
    """RPC method `MessageReceived` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "MessageReceived"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    date: Optional[int] = Field(None, alias="2")

class PinDialogs(BaleMethod):
    """RPC method `PinDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "PinDialogs"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")
    folder_id: Optional[int] = Field(None, alias="2")

class PinTopics(BaleMethod):
    """RPC method `PinTopics` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "PinTopics"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_ids: Optional[List[Any]] = Field(None, alias="2")

class ReorderFolders(BaleMethod):
    """RPC method `ReorderFolders` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "ReorderFolders"
    __returning__ = BaleObject

    folder_ids: Optional[List[int]] = Field(None, alias="1")

class ReorderPinnedDialogs(BaleMethod):
    """RPC method `ReorderPinnedDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "ReorderPinnedDialogs"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")
    folder_id: Optional[int] = Field(None, alias="2")

class ReorderPinnedTopics(BaleMethod):
    """RPC method `ReorderPinnedTopics` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "ReorderPinnedTopics"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_ids: Optional[List[Any]] = Field(None, alias="2")

class SendMultiMediaMessage(BaleMethod):
    """RPC method `SendMultiMediaMessage` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "SendMultiMediaMessage"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    multi_media: Optional[List[Any]] = Field(None, alias="2")
    replied_message: Optional[Any] = Field(None, alias="3")
    grouped_id: Optional[int] = Field(None, alias="4")
    thread_id: Optional[Any] = Field(None, alias="5")

class SetTopicsView(BaleMethod):
    """RPC method `SetTopicsView` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "SetTopicsView"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topics_view: Optional[int] = Field(None, alias="2")

class UnArchiveDialogs(BaleMethod):
    """RPC method `UnArchiveDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "UnArchiveDialogs"
    __returning__ = BaleObject

    ex_peers: Optional[List[Any]] = Field(None, alias="1")

class UnpinDialogs(BaleMethod):
    """RPC method `UnpinDialogs` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "UnpinDialogs"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")
    folder_id: Optional[int] = Field(None, alias="2")

class UnpinTopics(BaleMethod):
    """RPC method `UnpinTopics` on service `Services.MESSAGING`."""

    __service__ = Services.MESSAGING.value
    __method__ = "UnpinTopics"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_ids: Optional[List[Any]] = Field(None, alias="2")

__all__ = (
    "ArchiveDialogs",
    "ClearTopic",
    "CreateFolder",
    "CreateReservedFolder",
    "CreateThread",
    "CreateTopic",
    "DeleteFolder",
    "DeleteTopic",
    "EditFolder",
    "EditTopic",
    "FetchProtectedMessage",
    "GetDiscussionMessage",
    "GetMessagesRepliesInfo",
    "GetTopicByID",
    "GetTopics",
    "LoadFolderDialogs",
    "LoadFolders",
    "LoadGroupedDialogs",
    "LoadPeerDialogs",
    "LoadPeers",
    "LoadPinnedDialogs",
    "LoadReplies",
    "MarkDialogsAsRead",
    "MarkDialogsAsUnread",
    "MentionRead",
    "MessageReceived",
    "PinDialogs",
    "PinTopics",
    "ReorderFolders",
    "ReorderPinnedDialogs",
    "ReorderPinnedTopics",
    "SendMultiMediaMessage",
    "SetTopicsView",
    "UnArchiveDialogs",
    "UnpinDialogs",
    "UnpinTopics",
)
