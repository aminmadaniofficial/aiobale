from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetGiftPacketPaymentToken(BaleMethod):
    """RPC method `GetGiftPacketPaymentToken` on service `Services.GIFT_PACKET`."""

    __service__ = Services.GIFT_PACKET.value
    __method__ = "GetGiftPacketPaymentToken"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    peer: Optional[Any] = Field(None, alias="3")
    message: Optional[Any] = Field(None, alias="4")

__all__ = (
    "GetGiftPacketPaymentToken",
)
