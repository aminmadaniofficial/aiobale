from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ReportDismiss(BaleMethod):
    """RPC method `ReportDismiss` on service `Services.REPORT`."""

    __service__ = Services.REPORT.value
    __method__ = "ReportDismiss"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="2")

__all__ = (
    "ReportDismiss",
)
