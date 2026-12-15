from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class Send(BaleMethod):
    """RPC method `Send` on service `Services.FANOOS`."""

    __service__ = Services.FANOOS.value
    __method__ = "Send"
    __returning__ = BaleObject

    event_name: Optional[str] = Field(None, alias="1")
    items: Optional[Any] = Field(None, alias="2")
    date: Optional[int] = Field(None, alias="3")

class SendBatch(BaleMethod):
    """RPC method `SendBatch` on service `Services.FANOOS`."""

    __service__ = Services.FANOOS.value
    __method__ = "SendBatch"
    __returning__ = BaleObject

    events: Optional[List[Any]] = Field(None, alias="1")

__all__ = (
    "Send",
    "SendBatch",
)
