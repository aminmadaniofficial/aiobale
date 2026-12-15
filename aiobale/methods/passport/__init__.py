from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetPassportGroup(BaleMethod):
    """RPC method `GetPassportGroup` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "GetPassportGroup"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    language: Optional[Any] = Field(None, alias="2")

class GetPassportGroupList(BaleMethod):
    """RPC method `GetPassportGroupList` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "GetPassportGroupList"
    __returning__ = BaleObject

    language: Optional[Any] = Field(None, alias="1")

class GetPassportInfo(BaleMethod):
    """RPC method `GetPassportInfo` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "GetPassportInfo"
    __returning__ = BaleObject

    language: Optional[Any] = Field(None, alias="1")

class HasPassportInfo(BaleMethod):
    """RPC method `HasPassportInfo` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "HasPassportInfo"
    __returning__ = BaleObject

class LoadFormLink(BaleMethod):
    """RPC method `LoadFormLink` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "LoadFormLink"
    __returning__ = BaleObject

    link: Optional[str] = Field(None, alias="1")
    language: Optional[Any] = Field(None, alias="2")

class RemovePassportInfo(BaleMethod):
    """RPC method `RemovePassportInfo` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "RemovePassportInfo"
    __returning__ = BaleObject

class SetPassportGroup(BaleMethod):
    """RPC method `SetPassportGroup` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "SetPassportGroup"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    values: Optional[List[Any]] = Field(None, alias="2")
    language: Optional[Any] = Field(None, alias="3")

class SetPassportInfo(BaleMethod):
    """RPC method `SetPassportInfo` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "SetPassportInfo"
    __returning__ = BaleObject

    values: Optional[List[Any]] = Field(None, alias="1")
    language: Optional[Any] = Field(None, alias="2")

class SetPassportInfoByLink(BaleMethod):
    """RPC method `SetPassportInfoByLink` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "SetPassportInfoByLink"
    __returning__ = BaleObject

    link_id: Optional[str] = Field(None, alias="1")

class SubmitForm(BaleMethod):
    """RPC method `SubmitForm` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "SubmitForm"
    __returning__ = BaleObject

    link_id: Optional[str] = Field(None, alias="1")
    values: Optional[List[Any]] = Field(None, alias="2")
    language: Optional[Any] = Field(None, alias="3")

class ValidateField(BaleMethod):
    """RPC method `ValidateField` on service `Services.PASSPORT`."""

    __service__ = Services.PASSPORT.value
    __method__ = "ValidateField"
    __returning__ = BaleObject

    value: Optional[Any] = Field(None, alias="1")
    language: Optional[Any] = Field(None, alias="2")

__all__ = (
    "GetPassportGroup",
    "GetPassportGroupList",
    "GetPassportInfo",
    "HasPassportInfo",
    "LoadFormLink",
    "RemovePassportInfo",
    "SetPassportGroup",
    "SetPassportInfo",
    "SetPassportInfoByLink",
    "SubmitForm",
    "ValidateField",
)
