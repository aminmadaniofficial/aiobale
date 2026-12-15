from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetMarketingToolsConfig(BaleMethod):
    """RPC method `GetMarketingToolsConfig` on service `Services.PISHVAZ`."""

    __service__ = Services.PISHVAZ.value
    __method__ = "GetMarketingToolsConfig"
    __returning__ = BaleObject

class GetOnboardingPage(BaleMethod):
    """RPC method `GetOnboardingPage` on service `Services.PISHVAZ`."""

    __service__ = Services.PISHVAZ.value
    __method__ = "GetOnboardingPage"
    __returning__ = BaleObject

class GetOnboardingPageData(BaleMethod):
    """RPC method `GetOnboardingPageData` on service `Services.PISHVAZ`."""

    __service__ = Services.PISHVAZ.value
    __method__ = "GetOnboardingPageData"
    __returning__ = BaleObject

class SetMarketingToolAction(BaleMethod):
    """RPC method `SetMarketingToolAction` on service `Services.PISHVAZ`."""

    __service__ = Services.PISHVAZ.value
    __method__ = "SetMarketingToolAction"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")
    action_type: Optional[int] = Field(None, alias="2")

__all__ = (
    "GetMarketingToolsConfig",
    "GetOnboardingPage",
    "GetOnboardingPageData",
    "SetMarketingToolAction",
)
