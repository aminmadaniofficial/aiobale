from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetContactsPresences(BaleMethod):
    """RPC method `GetContactsPresences` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "GetContactsPresences"
    __returning__ = BaleObject

    limit: Optional[Any] = Field(None, alias="1")

class GetGroupMembersPresences(BaleMethod):
    """RPC method `GetGroupMembersPresences` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "GetGroupMembersPresences"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetGroupOnlineCount(BaleMethod):
    """RPC method `GetGroupOnlineCount` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "GetGroupOnlineCount"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetUsersPresence(BaleMethod):
    """RPC method `GetUsersPresence` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "GetUsersPresence"
    __returning__ = BaleObject

    user_ids: Optional[List[int]] = Field(None, alias="1")
    do_subscribe: Optional[Any] = Field(None, alias="2")

class SubscribeFromGroupOnline(BaleMethod):
    """RPC method `SubscribeFromGroupOnline` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "SubscribeFromGroupOnline"
    __returning__ = BaleObject

    groups: Optional[List[Any]] = Field(None, alias="1")

class SubscribeFromOnline(BaleMethod):
    """RPC method `SubscribeFromOnline` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "SubscribeFromOnline"
    __returning__ = BaleObject

    users: Optional[List[Any]] = Field(None, alias="1")

class SubscribeToGroupOnline(BaleMethod):
    """RPC method `SubscribeToGroupOnline` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "SubscribeToGroupOnline"
    __returning__ = BaleObject

    groups: Optional[List[Any]] = Field(None, alias="1")

class SubscribeToOnline(BaleMethod):
    """RPC method `SubscribeToOnline` on service `Services.PRESENCE`."""

    __service__ = Services.PRESENCE.value
    __method__ = "SubscribeToOnline"
    __returning__ = BaleObject

    users: Optional[List[Any]] = Field(None, alias="1")

__all__ = (
    "GetContactsPresences",
    "GetGroupMembersPresences",
    "GetGroupOnlineCount",
    "GetUsersPresence",
    "SubscribeFromGroupOnline",
    "SubscribeFromOnline",
    "SubscribeToGroupOnline",
    "SubscribeToOnline",
)
