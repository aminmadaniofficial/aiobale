from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetInAppUpdate(BaleMethod):
    """RPC method `GetInAppUpdate` on service `Services.CONFIGS`."""

    __service__ = Services.CONFIGS.value
    __method__ = "GetInAppUpdate"
    __returning__ = BaleObject

__all__ = (
    "GetInAppUpdate",
)
