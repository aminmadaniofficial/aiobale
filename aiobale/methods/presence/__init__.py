from .set_online import SetOnline
from .typing import Typing
from .stop_typing import StopTyping


__all__ = (
    "SetOnline",
    "Typing",
    "StopTyping",
    "GetContactsPresences",
    "GetGroupMembersPresences",
    "GetGroupOnlineCount",
    "GetUsersPresence",
    "SubscribeFromGroupOnline",
    "SubscribeFromOnline",
    "SubscribeToGroupOnline",
    "SubscribeToOnline",
)

# --- Extended auto-extracted methods ---
from .extended import (
    GetContactsPresences,
    GetGroupMembersPresences,
    GetGroupOnlineCount,
    GetUsersPresence,
    SubscribeFromGroupOnline,
    SubscribeFromOnline,
    SubscribeToGroupOnline,
    SubscribeToOnline,
)
