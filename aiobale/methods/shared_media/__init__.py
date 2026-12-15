from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetActiveSharedMedia(BaleMethod):
    """RPC method `GetActiveSharedMedia` on service `Services.SHARED_MEDIA`."""

    __service__ = Services.SHARED_MEDIA.value
    __method__ = "GetActiveSharedMedia"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    topic_id: Optional[Any] = Field(None, alias="2")

class LoadMedia(BaleMethod):
    """RPC method `LoadMedia` on service `Services.SHARED_MEDIA`."""

    __service__ = Services.SHARED_MEDIA.value
    __method__ = "LoadMedia"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    date: Optional[Any] = Field(None, alias="2")
    content_type: Optional[int] = Field(None, alias="3")
    load_mode: Optional[int] = Field(None, alias="4")
    minimum_results: Optional[int] = Field(None, alias="5")
    topic_id: Optional[Any] = Field(None, alias="6")

__all__ = (
    "GetActiveSharedMedia",
    "LoadMedia",
)
