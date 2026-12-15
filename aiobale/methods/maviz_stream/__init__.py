from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetDifference(BaleMethod):
    """RPC method `GetDifference` on service `Services.MAVIZ_STREAM`."""

    __service__ = Services.MAVIZ_STREAM.value
    __method__ = "GetDifference"
    __returning__ = BaleObject

    route_sequences: Optional[List[Any]] = Field(None, alias="1")
    optimizations: Optional[List[int]] = Field(None, alias="2")

class SubscribeToThreadUpdates(BaleMethod):
    """RPC method `SubscribeToThreadUpdates` on service `Services.MAVIZ_STREAM`."""

    __service__ = Services.MAVIZ_STREAM.value
    __method__ = "SubscribeToThreadUpdates"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    thread_id: Optional[Any] = Field(None, alias="2")

class SubscribeToUpdates(BaleMethod):
    """RPC method `SubscribeToUpdates` on service `Services.MAVIZ_STREAM`."""

    __service__ = Services.MAVIZ_STREAM.value
    __method__ = "SubscribeToUpdates"
    __returning__ = BaleObject

    is_mt_proto: Optional[bool] = Field(None, alias="1")
    ignore_group_updates: Optional[bool] = Field(None, alias="2")

class UnsubscribeFromThreadUpdates(BaleMethod):
    """RPC method `UnsubscribeFromThreadUpdates` on service `Services.MAVIZ_STREAM`."""

    __service__ = Services.MAVIZ_STREAM.value
    __method__ = "UnsubscribeFromThreadUpdates"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    thread_id: Optional[Any] = Field(None, alias="2")

__all__ = (
    "GetDifference",
    "SubscribeToThreadUpdates",
    "SubscribeToUpdates",
    "UnsubscribeFromThreadUpdates",
)
