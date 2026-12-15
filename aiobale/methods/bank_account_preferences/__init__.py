from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ActivateYaraMessaging(BaleMethod):
    """RPC method `ActivateYaraMessaging` on service `Services.BANK_ACCOUNT_PREFERENCES`."""

    __service__ = Services.BANK_ACCOUNT_PREFERENCES.value
    __method__ = "ActivateYaraMessaging"
    __returning__ = BaleObject

    account_number: Optional[str] = Field(None, alias="1")

class EditPreference(BaleMethod):
    """RPC method `EditPreference` on service `Services.BANK_ACCOUNT_PREFERENCES`."""

    __service__ = Services.BANK_ACCOUNT_PREFERENCES.value
    __method__ = "EditPreference"
    __returning__ = BaleObject

    preference: Optional[Any] = Field(None, alias="1")

class GetMelliAccounts(BaleMethod):
    """RPC method `GetMelliAccounts` on service `Services.BANK_ACCOUNT_PREFERENCES`."""

    __service__ = Services.BANK_ACCOUNT_PREFERENCES.value
    __method__ = "GetMelliAccounts"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")

class GetPreferences(BaleMethod):
    """RPC method `GetPreferences` on service `Services.BANK_ACCOUNT_PREFERENCES`."""

    __service__ = Services.BANK_ACCOUNT_PREFERENCES.value
    __method__ = "GetPreferences"
    __returning__ = BaleObject

__all__ = (
    "ActivateYaraMessaging",
    "EditPreference",
    "GetMelliAccounts",
    "GetPreferences",
)
