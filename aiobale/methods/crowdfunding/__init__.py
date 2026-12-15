from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetParticipants(BaleMethod):
    """RPC method `GetParticipants` on service `Services.CROWDFUNDING`."""

    __service__ = Services.CROWDFUNDING.value
    __method__ = "GetParticipants"
    __returning__ = BaleObject

    message_id: Optional[Any] = Field(None, alias="1")
    limit: Optional[int] = Field(None, alias="3")
    offset: Optional[int] = Field(None, alias="4")

class GetTotalPaidAmount(BaleMethod):
    """RPC method `GetTotalPaidAmount` on service `Services.CROWDFUNDING`."""

    __service__ = Services.CROWDFUNDING.value
    __method__ = "GetTotalPaidAmount"
    __returning__ = BaleObject

    message_id: Optional[Any] = Field(None, alias="1")

__all__ = (
    "GetParticipants",
    "GetTotalPaidAmount",
)
