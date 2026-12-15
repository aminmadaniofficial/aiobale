from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CancelMessageStream(BaleMethod):
    """RPC method `CancelMessageStream` on service `Services.MESSAGE_STREAM`."""

    __service__ = Services.MESSAGE_STREAM.value
    __method__ = "CancelMessageStream"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")

class ReceiveMessageStream(BaleMethod):
    """RPC method `ReceiveMessageStream` on service `Services.MESSAGE_STREAM`."""

    __service__ = Services.MESSAGE_STREAM.value
    __method__ = "ReceiveMessageStream"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")
    from_chunk_id: Optional[Any] = Field(None, alias="3")

__all__ = (
    "CancelMessageStream",
    "ReceiveMessageStream",
)
