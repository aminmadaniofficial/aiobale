from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetTranscript(BaleMethod):
    """RPC method `GetTranscript` on service `Services.TURING_AI`."""

    __service__ = Services.TURING_AI.value
    __method__ = "GetTranscript"
    __returning__ = BaleObject

    voice: Optional[Any] = Field(None, alias="1")
    out_peer: Optional[Any] = Field(None, alias="2")
    message_id: Optional[Any] = Field(None, alias="3")

class SendEvent(BaleMethod):
    """RPC method `SendEvent` on service `Services.TURING_AI`."""

    __service__ = Services.TURING_AI.value
    __method__ = "SendEvent"
    __returning__ = BaleObject

    transcript_reaction_event: Optional[Any] = Field(None, alias="1")

__all__ = (
    "GetTranscript",
    "SendEvent",
)
