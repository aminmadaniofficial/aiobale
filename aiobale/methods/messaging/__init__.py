from .clear_chat import ClearChat
from .delete_message import DeleteMessage
from .forward_message import ForwardMessages
from .message_read import MessageRead
from .send_message import SendMessage
from .update_message import UpdateMessage
from .delete_chat import DeleteChat
from .load_history import LoadHistory
from .pin_message import PinMessage
from .unpin_messages import UnPinMessages
from .load_pinned import LoadPinnedMessages
from .load_dialogs import LoadDialogs


__all__ = (
    "ClearChat",
    "DeleteMessage",
    "ForwardMessages",
    "MessageRead",
    "SendMessage",
    "UpdateMessage",
    "DeleteChat",
    "LoadHistory",
    "PinMessage",
    "UnPinMessages",
    "LoadPinnedMessages",
    "LoadDialogs",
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

# --- Extended auto-extracted methods ---
from .extended import (
    ArchiveDialogs,
    ClearTopic,
    CreateFolder,
    CreateReservedFolder,
    CreateThread,
    CreateTopic,
    DeleteFolder,
    DeleteTopic,
    EditFolder,
    EditTopic,
    FetchProtectedMessage,
    GetDiscussionMessage,
    GetMessagesRepliesInfo,
    GetTopicByID,
    GetTopics,
    LoadFolderDialogs,
    LoadFolders,
    LoadGroupedDialogs,
    LoadPeerDialogs,
    LoadPeers,
    LoadPinnedDialogs,
    LoadReplies,
    MarkDialogsAsRead,
    MarkDialogsAsUnread,
    MentionRead,
    MessageReceived,
    PinDialogs,
    PinTopics,
    ReorderFolders,
    ReorderPinnedDialogs,
    ReorderPinnedTopics,
    SendMultiMediaMessage,
    SetTopicsView,
    UnArchiveDialogs,
    UnpinDialogs,
    UnpinTopics,
)
