from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetTopPeer(BaleMethod):
    """RPC method `GetTopPeer` on service `Services.TOP_PEER`."""

    __service__ = Services.TOP_PEER.value
    __method__ = "GetTopPeer"
    __returning__ = BaleObject

class RemovePeer(BaleMethod):
    """RPC method `RemovePeer` on service `Services.TOP_PEER`."""

    __service__ = Services.TOP_PEER.value
    __method__ = "RemovePeer"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

__all__ = (
    "GetTopPeer",
    "RemovePeer",
)
