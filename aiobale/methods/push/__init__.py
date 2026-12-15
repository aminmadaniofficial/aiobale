from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class RegisterGooglePush(BaleMethod):
    """RPC method `RegisterGooglePush` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "RegisterGooglePush"
    __returning__ = BaleObject

    project_id: Optional[int] = Field(None, alias="1")
    token: Optional[str] = Field(None, alias="2")

class RegisterPush(BaleMethod):
    """RPC method `RegisterPush` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "RegisterPush"
    __returning__ = BaleObject

    register_: Optional[Any] = Field(None, alias="1")
    push_version: Optional[int] = Field(None, alias="2")

class SetConfig(BaleMethod):
    """RPC method `SetConfig` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "SetConfig"
    __returning__ = BaleObject

    config: Optional[Any] = Field(None, alias="1")

class UnregisterAllPushCredentials(BaleMethod):
    """RPC method `UnregisterAllPushCredentials` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "UnregisterAllPushCredentials"
    __returning__ = BaleObject

class UnregisterGooglePush(BaleMethod):
    """RPC method `UnregisterGooglePush` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "UnregisterGooglePush"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")

class UnregisterPush(BaleMethod):
    """RPC method `UnregisterPush` on service `Services.PUSH`."""

    __service__ = Services.PUSH.value
    __method__ = "UnregisterPush"
    __returning__ = BaleObject

    unregister: Optional[Any] = Field(None, alias="1")

__all__ = (
    "RegisterGooglePush",
    "RegisterPush",
    "SetConfig",
    "UnregisterAllPushCredentials",
    "UnregisterGooglePush",
    "UnregisterPush",
)
