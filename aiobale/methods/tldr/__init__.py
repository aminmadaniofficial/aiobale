from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetLinkPreview(BaleMethod):
    """RPC method `GetLinkPreview` on service `Services.TLDR`."""

    __service__ = Services.TLDR.value
    __method__ = "GetLinkPreview"
    __returning__ = BaleObject

    url: Optional[str] = Field(None, alias="1")

class GetLinkSummary(BaleMethod):
    """RPC method `GetLinkSummary` on service `Services.TLDR`."""

    __service__ = Services.TLDR.value
    __method__ = "GetLinkSummary"
    __returning__ = BaleObject

    url: Optional[str] = Field(None, alias="1")

__all__ = (
    "GetLinkPreview",
    "GetLinkSummary",
)
