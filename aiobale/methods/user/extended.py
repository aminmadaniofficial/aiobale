from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddCard(BaleMethod):
    """RPC method `AddCard` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "AddCard"
    __returning__ = BaleObject

    bank_code: Optional[str] = Field(None, alias="1")

class ChangeDefaultCardNumber(BaleMethod):
    """RPC method `ChangeDefaultCardNumber` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "ChangeDefaultCardNumber"
    __returning__ = BaleObject

    default_card_number: Optional[Any] = Field(None, alias="1")

class ChangePhoneNumber(BaleMethod):
    """RPC method `ChangePhoneNumber` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "ChangePhoneNumber"
    __returning__ = BaleObject

    phone_number: Optional[int] = Field(None, alias="1")

class ConfirmPhoneNumber(BaleMethod):
    """RPC method `ConfirmPhoneNumber` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "ConfirmPhoneNumber"
    __returning__ = BaleObject

    code: Optional[str] = Field(None, alias="1")

class EditAvatar(BaleMethod):
    """RPC method `EditAvatar` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "EditAvatar"
    __returning__ = BaleObject

    file_location: Optional[Any] = Field(None, alias="1")

class EditBirthDate(BaleMethod):
    """RPC method `EditBirthDate` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "EditBirthDate"
    __returning__ = BaleObject

    date: Optional[int] = Field(None, alias="1")

class EditMyPreferredLanguages(BaleMethod):
    """RPC method `EditMyPreferredLanguages` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "EditMyPreferredLanguages"
    __returning__ = BaleObject

    preferred_languages: Optional[List[str]] = Field(None, alias="1")

class EditMyTimeZone(BaleMethod):
    """RPC method `EditMyTimeZone` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "EditMyTimeZone"
    __returning__ = BaleObject

    tz: Optional[str] = Field(None, alias="1")

class EditSex(BaleMethod):
    """RPC method `EditSex` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "EditSex"
    __returning__ = BaleObject

    sex: Optional[int] = Field(None, alias="1")

class GetFullUser(BaleMethod):
    """RPC method `GetFullUser` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "GetFullUser"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetUserFullPrivacy(BaleMethod):
    """RPC method `GetUserFullPrivacy` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "GetUserFullPrivacy"
    __returning__ = BaleObject

    user_id: Optional[int] = Field(None, alias="1")

class GetUserPrivacyStatus(BaleMethod):
    """RPC method `GetUserPrivacyStatus` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "GetUserPrivacyStatus"
    __returning__ = BaleObject

    user_id: Optional[int] = Field(None, alias="1")
    type: Optional[int] = Field(None, alias="2")

class GetUsersDefaultCardNumber(BaleMethod):
    """RPC method `GetUsersDefaultCardNumber` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "GetUsersDefaultCardNumber"
    __returning__ = BaleObject

    user_id: Optional[List[int]] = Field(None, alias="1")

class IsNameAllowed(BaleMethod):
    """RPC method `IsNameAllowed` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "IsNameAllowed"
    __returning__ = BaleObject

    name: Optional[str] = Field(None, alias="1")

class LoadAvatars(BaleMethod):
    """RPC method `LoadAvatars` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "LoadAvatars"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class LoadFullUsersSequentially(BaleMethod):
    """RPC method `LoadFullUsersSequentially` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "LoadFullUsersSequentially"
    __returning__ = BaleObject

    user_peers: Optional[List[Any]] = Field(None, alias="1")

class NotifyAboutDeviceInfo(BaleMethod):
    """RPC method `NotifyAboutDeviceInfo` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "NotifyAboutDeviceInfo"
    __returning__ = BaleObject

    preferred_languages: Optional[List[str]] = Field(None, alias="1")
    time_zone: Optional[Any] = Field(None, alias="2")

class RemoveAvatar(BaleMethod):
    """RPC method `RemoveAvatar` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "RemoveAvatar"
    __returning__ = BaleObject

    avater_id: Optional[Any] = Field(None, alias="1")

class RemoveDefaultCardNumber(BaleMethod):
    """RPC method `RemoveDefaultCardNumber` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "RemoveDefaultCardNumber"
    __returning__ = BaleObject

class SetUserPrivacyStatus(BaleMethod):
    """RPC method `SetUserPrivacyStatus` on service `Services.USER`."""

    __service__ = Services.USER.value
    __method__ = "SetUserPrivacyStatus"
    __returning__ = BaleObject

    user_id: Optional[int] = Field(None, alias="1")
    type: Optional[int] = Field(None, alias="2")
    status: Optional[int] = Field(None, alias="3")

__all__ = (
    "AddCard",
    "ChangeDefaultCardNumber",
    "ChangePhoneNumber",
    "ConfirmPhoneNumber",
    "EditAvatar",
    "EditBirthDate",
    "EditMyPreferredLanguages",
    "EditMyTimeZone",
    "EditSex",
    "GetFullUser",
    "GetUserFullPrivacy",
    "GetUserPrivacyStatus",
    "GetUsersDefaultCardNumber",
    "IsNameAllowed",
    "LoadAvatars",
    "LoadFullUsersSequentially",
    "NotifyAboutDeviceInfo",
    "RemoveAvatar",
    "RemoveDefaultCardNumber",
    "SetUserPrivacyStatus",
)
