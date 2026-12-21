"""
NOTE: Live smoke-tested on next-ws.bale.ai (2026-12-21):
`bale.evex.v1.Evex` returned `grpc_status=12 (UNIMPLEMENTED: unknown service)`.
Kept for backwards compatibility; deprecated/removed on Bale's current backend.
"""

from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetEvexCurrenciesList(BaleMethod):
    """RPC method `GetEvexCurrenciesList` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "GetEvexCurrenciesList"
    __returning__ = BaleObject

class GetEvexCurrencyPrice(BaleMethod):
    """RPC method `GetEvexCurrencyPrice` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "GetEvexCurrencyPrice"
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

class GetEvexPaymentToken(BaleMethod):
    """RPC method `GetEvexPaymentToken` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "GetEvexPaymentToken"
    __returning__ = BaleObject

    order_id: Optional[int] = Field(None, alias="1")

class GetListOfEvexDeliveryStations(BaleMethod):
    """RPC method `GetListOfEvexDeliveryStations` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "GetListOfEvexDeliveryStations"
    __returning__ = BaleObject

    delivery_station_type: Optional[int] = Field(None, alias="1")
    reason: Optional[int] = Field(None, alias="2")
    exit_date: Optional[str] = Field(None, alias="3")
    bank_type: Optional[int] = Field(None, alias="4")
    should_return_capacity: Optional[Any] = Field(None, alias="5")

class GetValidBanks(BaleMethod):
    """RPC method `GetValidBanks` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "GetValidBanks"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")
    account_national_code: Optional[Any] = Field(None, alias="2")

class LoadEvexHistory(BaleMethod):
    """RPC method `LoadEvexHistory` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "LoadEvexHistory"
    __returning__ = BaleObject

class VerifyUserEvexAuthority(BaleMethod):
    """RPC method `VerifyUserEvexAuthority` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "VerifyUserEvexAuthority"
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

class VerifyUserEvexExtraInfo(BaleMethod):
    """RPC method `VerifyUserEvexExtraInfo` on service `Services.EVEX`."""

    __service__ = Services.EVEX.value
    __method__ = "VerifyUserEvexExtraInfo"
    __returning__ = BaleObject

    nakhoda_info: Optional[Any] = Field(None, alias="1")

__all__ = (
    "GetEvexCurrenciesList",
    "GetEvexCurrencyPrice",
    "GetEvexPaymentToken",
    "GetListOfEvexDeliveryStations",
    "GetValidBanks",
    "LoadEvexHistory",
    "VerifyUserEvexAuthority",
    "VerifyUserEvexExtraInfo",
)
