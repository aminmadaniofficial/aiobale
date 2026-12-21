"""
NOTE: Live smoke-tested on next-ws.bale.ai (2026-12-21):
`bale.arbaeen.v1.Arbaeen` returned `grpc_status=12 (UNIMPLEMENTED: unknown service)`.
Kept for backwards compatibility; seasonal/deprecated on Bale's current backend.
"""

from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CashPaymentCallback(BaleMethod):
    """RPC method `CashPaymentCallback` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "CashPaymentCallback"
    __returning__ = BaleObject

    payment_code: Optional[str] = Field(None, alias="1")
    national_code: Optional[str] = Field(None, alias="2")
    user_id: Optional[int] = Field(None, alias="3")
    order_id: Optional[int] = Field(None, alias="4")

class GetAdminStationList(BaleMethod):
    """RPC method `GetAdminStationList` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetAdminStationList"
    __returning__ = BaleObject

class GetArbaeenCurrenciesList(BaleMethod):
    """RPC method `GetArbaeenCurrenciesList` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetArbaeenCurrenciesList"
    __returning__ = BaleObject

class GetArbaeenCurrencyPrice(BaleMethod):
    """RPC method `GetArbaeenCurrencyPrice` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetArbaeenCurrencyPrice"
    __returning__ = BaleObject

    currency_type: Optional[int] = Field(None, alias="1")
    currency_amount: Optional[int] = Field(None, alias="2")
    reason: Optional[int] = Field(None, alias="3")
    country_code: Optional[int] = Field(None, alias="4")
    exit_date: Optional[str] = Field(None, alias="5")
    national_code: Optional[str] = Field(None, alias="6")
    delivery_station_type: Optional[int] = Field(None, alias="7")
    station_id: Optional[str] = Field(None, alias="8")
    bank_type: Optional[int] = Field(None, alias="9")

class GetArbaeenPaymentToken(BaleMethod):
    """RPC method `GetArbaeenPaymentToken` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetArbaeenPaymentToken"
    __returning__ = BaleObject

    order_id: Optional[int] = Field(None, alias="1")

class GetListOfArbaeenDeliveryStations(BaleMethod):
    """RPC method `GetListOfArbaeenDeliveryStations` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetListOfArbaeenDeliveryStations"
    __returning__ = BaleObject

    delivery_station_type: Optional[int] = Field(None, alias="1")
    reason: Optional[int] = Field(None, alias="2")
    exit_date: Optional[str] = Field(None, alias="3")
    bank_type: Optional[int] = Field(None, alias="4")
    should_return_capacity: Optional[Any] = Field(None, alias="5")

class GetListOfBoxOffice(BaleMethod):
    """RPC method `GetListOfBoxOffice` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetListOfBoxOffice"
    __returning__ = BaleObject

    station_id: Optional[str] = Field(None, alias="1")
    exit_date: Optional[str] = Field(None, alias="2")

class GetListOfBranches(BaleMethod):
    """RPC method `GetListOfBranches` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetListOfBranches"
    __returning__ = BaleObject

    state_id: Optional[str] = Field(None, alias="1")
    exit_date: Optional[str] = Field(None, alias="2")

class GetListOfStates(BaleMethod):
    """RPC method `GetListOfStates` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetListOfStates"
    __returning__ = BaleObject

class GetRate(BaleMethod):
    """RPC method `GetRate` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetRate"
    __returning__ = BaleObject

class GetSuggestedGroups(BaleMethod):
    """RPC method `GetSuggestedGroups` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetSuggestedGroups"
    __returning__ = BaleObject

class GetValidArbaeenBanks(BaleMethod):
    """RPC method `GetValidArbaeenBanks` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "GetValidArbaeenBanks"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")
    account_national_code: Optional[Any] = Field(None, alias="2")

class LoadArbaeenHistory(BaleMethod):
    """RPC method `LoadArbaeenHistory` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "LoadArbaeenHistory"
    __returning__ = BaleObject

class SendOTP(BaleMethod):
    """RPC method `SendOTP` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "SendOTP"
    __returning__ = BaleObject

    phone_number: Optional[str] = Field(None, alias="1")

class StartBot(BaleMethod):
    """RPC method `StartBot` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "StartBot"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class UserHasAccess(BaleMethod):
    """RPC method `UserHasAccess` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "UserHasAccess"
    __returning__ = BaleObject

class VerifyOTP(BaleMethod):
    """RPC method `VerifyOTP` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "VerifyOTP"
    __returning__ = BaleObject

    phone_number: Optional[str] = Field(None, alias="1")
    code: Optional[str] = Field(None, alias="2")

class VerifyUserArbaeenAuthority(BaleMethod):
    """RPC method `VerifyUserArbaeenAuthority` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "VerifyUserArbaeenAuthority"
    __returning__ = BaleObject

    first_name: Optional[str] = Field(None, alias="1")
    last_name: Optional[str] = Field(None, alias="2")
    national_code: Optional[str] = Field(None, alias="3")
    passport_code: Optional[str] = Field(None, alias="4")
    postal_code: Optional[str] = Field(None, alias="5")
    birth_date: Optional[str] = Field(None, alias="6")
    father_name: Optional[str] = Field(None, alias="7")
    sh_id: Optional[str] = Field(None, alias="8")
    bank_type: Optional[int] = Field(None, alias="9")
    phone_number: Optional[str] = Field(None, alias="10")

class VerifyUserArbaeenExtraInfo(BaleMethod):
    """RPC method `VerifyUserArbaeenExtraInfo` on service `Services.ARBAEEN`."""

    __service__ = Services.ARBAEEN.value
    __method__ = "VerifyUserArbaeenExtraInfo"
    __returning__ = BaleObject

    nakhoda_info: Optional[Any] = Field(None, alias="1")

__all__ = (
    "CashPaymentCallback",
    "GetAdminStationList",
    "GetArbaeenCurrenciesList",
    "GetArbaeenCurrencyPrice",
    "GetArbaeenPaymentToken",
    "GetListOfArbaeenDeliveryStations",
    "GetListOfBoxOffice",
    "GetListOfBranches",
    "GetListOfStates",
    "GetRate",
    "GetSuggestedGroups",
    "GetValidArbaeenBanks",
    "LoadArbaeenHistory",
    "SendOTP",
    "StartBot",
    "UserHasAccess",
    "VerifyOTP",
    "VerifyUserArbaeenAuthority",
    "VerifyUserArbaeenExtraInfo",
)
