from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetMenuButton(BaleMethod):
    """RPC method `GetMenuButton` on service `Services.APPZAR`."""

    __service__ = Services.APPZAR.value
    __method__ = "GetMenuButton"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")

class GetMiniAppUrl(BaleMethod):
    """RPC method `GetMiniAppUrl` on service `Services.APPZAR`."""

    __service__ = Services.APPZAR.value
    __method__ = "GetMiniAppUrl"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")
    screen_mode: Optional[int] = Field(None, alias="2")
    theme_params: Optional[Any] = Field(None, alias="3")
    main: Optional[Any] = Field(None, alias="4")
    menu_button: Optional[Any] = Field(None, alias="5")
    keyboard_button: Optional[Any] = Field(None, alias="6")
    direct_link: Optional[Any] = Field(None, alias="7")

class InvokeCustomMethod(BaleMethod):
    """RPC method `InvokeCustomMethod` on service `Services.APPZAR`."""

    __service__ = Services.APPZAR.value
    __method__ = "InvokeCustomMethod"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")
    method: Optional[str] = Field(None, alias="2")
    params: Optional[str] = Field(None, alias="3")

__all__ = (
    "GetMenuButton",
    "GetMiniAppUrl",
    "InvokeCustomMethod",
)
