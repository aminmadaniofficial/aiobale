from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetCurrenciesList(BaleMethod):
    """RPC method `GetCurrenciesList` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetCurrenciesList"
    __returning__ = BaleObject

class GetCurrencyPrice(BaleMethod):
    """RPC method `GetCurrencyPrice` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetCurrencyPrice"
    __returning__ = BaleObject

    currency_type: Optional[int] = Field(None, alias="1")
    currency_amount: Optional[int] = Field(None, alias="2")
    reason: Optional[int] = Field(None, alias="3")
    country_code: Optional[int] = Field(None, alias="4")
    exit_date: Optional[str] = Field(None, alias="5")
    national_code: Optional[str] = Field(None, alias="6")
    delivery_station_type: Optional[int] = Field(None, alias="7")
    station_id: Optional[str] = Field(None, alias="8")

class GetExchangeOrderInfo(BaleMethod):
    """RPC method `GetExchangeOrderInfo` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetExchangeOrderInfo"
    __returning__ = BaleObject

    order_id: Optional[int] = Field(None, alias="1")

class GetExchangePaymentToken(BaleMethod):
    """RPC method `GetExchangePaymentToken` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetExchangePaymentToken"
    __returning__ = BaleObject

    order_id: Optional[int] = Field(None, alias="9")
    call_back: Optional[str] = Field(None, alias="10")

class GetInitialConfig(BaleMethod):
    """RPC method `GetInitialConfig` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetInitialConfig"
    __returning__ = BaleObject

    origin: Optional[str] = Field(None, alias="1")

class GetListOfDeliveryStations(BaleMethod):
    """RPC method `GetListOfDeliveryStations` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetListOfDeliveryStations"
    __returning__ = BaleObject

    delivery_station_type: Optional[int] = Field(None, alias="1")
    reason: Optional[int] = Field(None, alias="2")
    exit_date: Optional[str] = Field(None, alias="3")

class GetTravelCurrencyOrderInDetail(BaleMethod):
    """RPC method `GetTravelCurrencyOrderInDetail` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetTravelCurrencyOrderInDetail"
    __returning__ = BaleObject

    phone_number: Optional[str] = Field(None, alias="1")
    national_code: Optional[str] = Field(None, alias="2")
    user_id: Optional[int] = Field(None, alias="3")

class GetUserIcmsInfo(BaleMethod):
    """RPC method `GetUserIcmsInfo` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "GetUserIcmsInfo"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")
    birth_date: Optional[str] = Field(None, alias="2")

class LoadExchangeHistory(BaleMethod):
    """RPC method `LoadExchangeHistory` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "LoadExchangeHistory"
    __returning__ = BaleObject

class VerifyUserExchangeAuthority(BaleMethod):
    """RPC method `VerifyUserExchangeAuthority` on service `Services.EXCHANGE`."""

    __service__ = Services.EXCHANGE.value
    __method__ = "VerifyUserExchangeAuthority"
    __returning__ = BaleObject

    first_name: Optional[str] = Field(None, alias="1")
    last_name: Optional[str] = Field(None, alias="2")
    national_code: Optional[str] = Field(None, alias="3")
    passport_code: Optional[str] = Field(None, alias="4")
    postal_code: Optional[str] = Field(None, alias="5")
    birth_date: Optional[str] = Field(None, alias="6")
    father_name: Optional[str] = Field(None, alias="7")
    sh_id: Optional[str] = Field(None, alias="8")
    is_valid: Optional[bool] = Field(None, alias="9")

__all__ = (
    "GetCurrenciesList",
    "GetCurrencyPrice",
    "GetExchangeOrderInfo",
    "GetExchangePaymentToken",
    "GetInitialConfig",
    "GetListOfDeliveryStations",
    "GetTravelCurrencyOrderInDetail",
    "GetUserIcmsInfo",
    "LoadExchangeHistory",
    "VerifyUserExchangeAuthority",
)
