from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CheckPassword(BaleMethod):
    """RPC method `CheckPassword` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "CheckPassword"
    __returning__ = BaleObject

    password: Optional[str] = Field(None, alias="1")
    services_type: Optional[int] = Field(None, alias="2")

class CheckPasswordSet(BaleMethod):
    """RPC method `CheckPasswordSet` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "CheckPasswordSet"
    __returning__ = BaleObject

class DeletePassword(BaleMethod):
    """RPC method `DeletePassword` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "DeletePassword"
    __returning__ = BaleObject

    otp: Optional[int] = Field(None, alias="1")

class ForgetPassword(BaleMethod):
    """RPC method `ForgetPassword` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "ForgetPassword"
    __returning__ = BaleObject

class RamzSendOTP(BaleMethod):
    """RPC method `SendOTP` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "SendOTP"
    __returning__ = BaleObject

class SetPassword(BaleMethod):
    """RPC method `SetPassword` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "SetPassword"
    __returning__ = BaleObject

    password: Optional[str] = Field(None, alias="1")

class ValidateOTP(BaleMethod):
    """RPC method `ValidateOTP` on service `Services.RAMZ`."""

    __service__ = Services.RAMZ.value
    __method__ = "ValidateOTP"
    __returning__ = BaleObject

    otp: Optional[int] = Field(None, alias="1")
    services_type: Optional[int] = Field(None, alias="2")

__all__ = (
    "CheckPassword",
    "CheckPasswordSet",
    "DeletePassword",
    "ForgetPassword",
    "RamzSendOTP",
    "SetPassword",
    "ValidateOTP",
)
