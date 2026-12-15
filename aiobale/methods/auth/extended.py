from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ChangeLanguage(BaleMethod):
    """RPC method `ChangeLanguage` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "ChangeLanguage"
    __returning__ = BaleObject

    language: Optional[int] = Field(None, alias="1")

class ChangePhone(BaleMethod):
    """RPC method `ChangePhone` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "ChangePhone"
    __returning__ = BaleObject

    phone_number: Optional[int] = Field(None, alias="1")
    code: Optional[str] = Field(None, alias="2")
    transaction_hash: Optional[str] = Field(None, alias="3")

class DeleteAccount(BaleMethod):
    """RPC method `DeleteAccount` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "DeleteAccount"
    __returning__ = BaleObject

    code: Optional[str] = Field(None, alias="1")
    transaction_hash: Optional[str] = Field(None, alias="2")

class DisableTwoFactorAuthentication(BaleMethod):
    """RPC method `DisableTwoFactorAuthentication` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "DisableTwoFactorAuthentication"
    __returning__ = BaleObject

class EnableTwoFactorAuthentication(BaleMethod):
    """RPC method `EnableTwoFactorAuthentication` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "EnableTwoFactorAuthentication"
    __returning__ = BaleObject

    email: Optional[str] = Field(None, alias="1")
    password: Optional[str] = Field(None, alias="2")

class GetAuthSessions(BaleMethod):
    """RPC method `GetAuthSessions` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetAuthSessions"
    __returning__ = BaleObject

class GetBajeBamTicket(BaleMethod):
    """RPC method `GetBajeBamTicket` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetBajeBamTicket"
    __returning__ = BaleObject

    exp_date_time: Optional[int] = Field(None, alias="1")
    mobile_no: Optional[str] = Field(None, alias="2")

class GetBaleTicket(BaleMethod):
    """RPC method `GetBaleTicket` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetBaleTicket"
    __returning__ = BaleObject

    exp_date_time: Optional[int] = Field(None, alias="1")
    mobile_no: Optional[str] = Field(None, alias="2")
    client_id: Optional[str] = Field(None, alias="3")

class GetJWTToken(BaleMethod):
    """RPC method `GetJWTToken` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetJWTToken"
    __returning__ = BaleObject

class GetTicket(BaleMethod):
    """RPC method `GetTicket` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetTicket"
    __returning__ = BaleObject

    json_request: Optional[str] = Field(None, alias="1")
    json_sign: Optional[str] = Field(None, alias="2")

class GetUserIdToken(BaleMethod):
    """RPC method `GetUserIdToken` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "GetUserIdToken"
    __returning__ = BaleObject

    ticket: Optional[str] = Field(None, alias="1")

class IsTwoFactorAuthenticationEnabled(BaleMethod):
    """RPC method `IsTwoFactorAuthenticationEnabled` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "IsTwoFactorAuthenticationEnabled"
    __returning__ = BaleObject

class LogOut(BaleMethod):
    """RPC method `LogOut` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "LogOut"
    __returning__ = BaleObject

class RecoverPassword(BaleMethod):
    """RPC method `RecoverPassword` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "RecoverPassword"
    __returning__ = BaleObject

    transaction_hash: Optional[str] = Field(None, alias="2")

class SendChangePhoneVerificationCode(BaleMethod):
    """RPC method `SendChangePhoneVerificationCode` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "SendChangePhoneVerificationCode"
    __returning__ = BaleObject

class SendDeleteAccountVerificationCode(BaleMethod):
    """RPC method `SendDeleteAccountVerificationCode` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "SendDeleteAccountVerificationCode"
    __returning__ = BaleObject

class SetNewPassword(BaleMethod):
    """RPC method `SetNewPassword` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "SetNewPassword"
    __returning__ = BaleObject

    new_password: Optional[str] = Field(None, alias="1")
    transaction_hash: Optional[str] = Field(None, alias="2")

class TerminateAllSessions(BaleMethod):
    """RPC method `TerminateAllSessions` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "TerminateAllSessions"
    __returning__ = BaleObject

class TerminateSession(BaleMethod):
    """RPC method `TerminateSession` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "TerminateSession"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")

class VerifyEmail(BaleMethod):
    """RPC method `VerifyEmail` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "VerifyEmail"
    __returning__ = BaleObject

    email: Optional[str] = Field(None, alias="1")
    code: Optional[str] = Field(None, alias="2")

class VerifyPassword(BaleMethod):
    """RPC method `VerifyPassword` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "VerifyPassword"
    __returning__ = BaleObject

    password: Optional[str] = Field(None, alias="1")

class VerifyPasswordRecovery(BaleMethod):
    """RPC method `VerifyPasswordRecovery` on service `Services.AUTH`."""

    __service__ = Services.AUTH.value
    __method__ = "VerifyPasswordRecovery"
    __returning__ = BaleObject

    code: Optional[str] = Field(None, alias="1")
    transaction_hash: Optional[str] = Field(None, alias="2")

__all__ = (
    "ChangeLanguage",
    "ChangePhone",
    "DeleteAccount",
    "DisableTwoFactorAuthentication",
    "EnableTwoFactorAuthentication",
    "GetAuthSessions",
    "GetBajeBamTicket",
    "GetBaleTicket",
    "GetJWTToken",
    "GetTicket",
    "GetUserIdToken",
    "IsTwoFactorAuthenticationEnabled",
    "LogOut",
    "RecoverPassword",
    "SendChangePhoneVerificationCode",
    "SendDeleteAccountVerificationCode",
    "SetNewPassword",
    "TerminateAllSessions",
    "TerminateSession",
    "VerifyEmail",
    "VerifyPassword",
    "VerifyPasswordRecovery",
)
