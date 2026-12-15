from .start_phone_auth import StartPhoneAuth
from .validate_code import ValidateCode
from .validate_password import ValidatePassword
from .sign_out import SignOut
from .sign_up import SignUp


__all__ = (
    "StartPhoneAuth",
    "ValidateCode",
    "ValidatePassword",
    "SignOut",
    "SignUp",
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

# --- Extended auto-extracted methods ---
from .extended import (
    ChangeLanguage,
    ChangePhone,
    DeleteAccount,
    DisableTwoFactorAuthentication,
    EnableTwoFactorAuthentication,
    GetAuthSessions,
    GetBajeBamTicket,
    GetBaleTicket,
    GetJWTToken,
    GetTicket,
    GetUserIdToken,
    IsTwoFactorAuthenticationEnabled,
    LogOut,
    RecoverPassword,
    SendChangePhoneVerificationCode,
    SendDeleteAccountVerificationCode,
    SetNewPassword,
    TerminateAllSessions,
    TerminateSession,
    VerifyEmail,
    VerifyPassword,
    VerifyPasswordRecovery,
)
