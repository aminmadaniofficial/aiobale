from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class EnableShowReactionFlag(BaleMethod):
    """RPC method `EnableShowReactionFlag` on service `Services.ABACUS`."""

    __service__ = Services.ABACUS.value
    __method__ = "EnableShowReactionFlag"
    __returning__ = BaleObject

class GetShowReactionFlag(BaleMethod):
    """RPC method `GetShowReactionFlag` on service `Services.ABACUS`."""

    __service__ = Services.ABACUS.value
    __method__ = "GetShowReactionFlag"
    __returning__ = BaleObject

class LoadReactions(BaleMethod):
    """
    RPC method `LoadReactions` on service `Services.ABACUS`.

    Live-verified wire shapes:
      - `peer`: `OutPeer` dict `{"1": peer_type, "2": peer_id, "3": access_hash}`
      - `mids`: list of `MessageId` dicts `[{"1": message_id, "2": date_ms}]`
    """

    __service__ = Services.ABACUS.value
    __method__ = "LoadReactions"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    mids: Optional[List[Any]] = Field(None, alias="2")
    ignore_count_views: Optional[bool] = Field(None, alias="3")

class MessageReactionsRead(BaleMethod):
    """RPC method `MessageReactionsRead` on service `Services.ABACUS`."""

    __service__ = Services.ABACUS.value
    __method__ = "MessageReactionsRead"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")
    topic_id: Optional[Any] = Field(None, alias="3")

__all__ = (
    "EnableShowReactionFlag",
    "GetShowReactionFlag",
    "LoadReactions",
    "MessageReactionsRead",
)
