from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetWinnerIDs(BaleMethod):
    """RPC method `GetWinnerIDs` on service `Services.BALEBANK_GOLD_GIFT_PACKET`."""

    __service__ = Services.BALEBANK_GOLD_GIFT_PACKET.value
    __method__ = "GetWinnerIDs"
    __returning__ = BaleObject

    gift_packet_id: Optional[int] = Field(None, alias="1")

class OpenGoldGiftPacket(BaleMethod):
    """RPC method `OpenGoldGiftPacket` on service `Services.BALEBANK_GOLD_GIFT_PACKET`."""

    __service__ = Services.BALEBANK_GOLD_GIFT_PACKET.value
    __method__ = "OpenGoldGiftPacket"
    __returning__ = BaleObject

    gift_packet_id: Optional[int] = Field(None, alias="1")

class SendGoldGiftPacket(BaleMethod):
    """RPC method `SendGoldGiftPacket` on service `Services.BALEBANK_GOLD_GIFT_PACKET`."""

    __service__ = Services.BALEBANK_GOLD_GIFT_PACKET.value
    __method__ = "SendGoldGiftPacket"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="2")
    count: Optional[int] = Field(None, alias="3")
    description: Optional[str] = Field(None, alias="4")
    giving_type: Optional[int] = Field(None, alias="5")
    random_id: Optional[int] = Field(None, alias="6")
    peer: Optional[Any] = Field(None, alias="7")

__all__ = (
    "GetWinnerIDs",
    "OpenGoldGiftPacket",
    "SendGoldGiftPacket",
)
