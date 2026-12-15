from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetDiff(BaleMethod):
    """RPC method `GetDiff` on service `Services.GHASEDAK`."""

    __service__ = Services.GHASEDAK.value
    __method__ = "GetDiff"
    __returning__ = BaleObject

    states: Optional[List[Any]] = Field(None, alias="1")
    optimizations: Optional[List[int]] = Field(None, alias="2")
    no_recover_missing_groups: Optional[bool] = Field(None, alias="3")

class GetRoutesStates(BaleMethod):
    """RPC method `GetRoutesStates` on service `Services.GHASEDAK`."""

    __service__ = Services.GHASEDAK.value
    __method__ = "GetRoutesStates"
    __returning__ = BaleObject

    group_peers: Optional[List[Any]] = Field(None, alias="1")
    optimizations: Optional[List[int]] = Field(None, alias="2")

__all__ = (
    "GetDiff",
    "GetRoutesStates",
)
