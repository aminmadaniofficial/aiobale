from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class BuyCharge(BaleMethod):
    """RPC method `BuyCharge` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "BuyCharge"
    __returning__ = BaleObject

    wallet_token: Optional[str] = Field(None, alias="1")
    phone_number: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    operator_type: Optional[int] = Field(None, alias="4")
    remaining: Optional[Any] = Field(None, alias="5")
    charge_type: Optional[int] = Field(None, alias="6")
    target_user_id: Optional[Any] = Field(None, alias="7")
    voucher_id: Optional[Any] = Field(None, alias="8")

class BuyInternetBundle(BaleMethod):
    """RPC method `BuyInternetBundle` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "BuyInternetBundle"
    __returning__ = BaleObject

    wallet_token: Optional[str] = Field(None, alias="1")
    phone_number: Optional[str] = Field(None, alias="2")
    bundle_id: Optional[int] = Field(None, alias="3")
    operator_type: Optional[int] = Field(None, alias="4")
    remaining: Optional[Any] = Field(None, alias="5")
    target_user_id: Optional[Any] = Field(None, alias="6")

class DeleteRecentChargeOrder(BaleMethod):
    """RPC method `DeleteRecentChargeOrder` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "DeleteRecentChargeOrder"
    __returning__ = BaleObject

    access_hash: Optional[str] = Field(None, alias="1")

class DeleteRecentInternetBundleOrder(BaleMethod):
    """RPC method `DeleteRecentInternetBundleOrder` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "DeleteRecentInternetBundleOrder"
    __returning__ = BaleObject

    order_id: Optional[int] = Field(None, alias="1")

class GetAvailableCharges(BaleMethod):
    """RPC method `GetAvailableCharges` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetAvailableCharges"
    __returning__ = BaleObject

    operator: Optional[int] = Field(None, alias="1")
    charge_type: Optional[int] = Field(None, alias="2")

class GetInternetBundleList(BaleMethod):
    """RPC method `GetInternetBundleList` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetInternetBundleList"
    __returning__ = BaleObject

    operator_type: Optional[int] = Field(None, alias="1")
    sim_card_type: Optional[int] = Field(None, alias="2")
    phone_number: Optional[str] = Field(None, alias="3")

class GetInternetBundlePaymentToken(BaleMethod):
    """RPC method `GetInternetBundlePaymentToken` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetInternetBundlePaymentToken"
    __returning__ = BaleObject

    operator_type: Optional[int] = Field(None, alias="1")
    bundle_id: Optional[int] = Field(None, alias="2")
    phone_number: Optional[str] = Field(None, alias="3")
    target_user_id: Optional[Any] = Field(None, alias="4")

class GetRecentChargeOrders(BaleMethod):
    """RPC method `GetRecentChargeOrders` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetRecentChargeOrders"
    __returning__ = BaleObject

    count: Optional[int] = Field(None, alias="1")
    types: Optional[List[int]] = Field(None, alias="2")

class GetRecentInternetBundleOrders(BaleMethod):
    """RPC method `GetRecentInternetBundleOrders` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetRecentInternetBundleOrders"
    __returning__ = BaleObject

    count: Optional[int] = Field(None, alias="1")

class GetTopUpChargePaymentToken(BaleMethod):
    """RPC method `GetTopUpChargePaymentToken` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetTopUpChargePaymentToken"
    __returning__ = BaleObject

    provider_code: Optional[str] = Field(None, alias="1")
    topup_type: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    target_phone_number: Optional[str] = Field(None, alias="4")
    target_user_id: Optional[Any] = Field(None, alias="5")

class GetVoucherChargePaymentToken(BaleMethod):
    """RPC method `GetVoucherChargePaymentToken` on service `Services.CHARNET`."""

    __service__ = Services.CHARNET.value
    __method__ = "GetVoucherChargePaymentToken"
    __returning__ = BaleObject

    provider_code: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="3")
    target_user_id: Optional[Any] = Field(None, alias="4")

__all__ = (
    "BuyCharge",
    "BuyInternetBundle",
    "DeleteRecentChargeOrder",
    "DeleteRecentInternetBundleOrder",
    "GetAvailableCharges",
    "GetInternetBundleList",
    "GetInternetBundlePaymentToken",
    "GetRecentChargeOrders",
    "GetRecentInternetBundleOrders",
    "GetTopUpChargePaymentToken",
    "GetVoucherChargePaymentToken",
)
