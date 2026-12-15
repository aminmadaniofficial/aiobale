from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class BuyFastCharge(BaleMethod):
    """RPC method `BuyFastCharge` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "BuyFastCharge"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    phone_number: Optional[Any] = Field(None, alias="2")
    operator: Optional[int] = Field(None, alias="3")
    charge_type: Optional[int] = Field(None, alias="4")

class GetCardRemain(BaleMethod):
    """RPC method `GetCardRemain` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetCardRemain"
    __returning__ = BaleObject

    card_number: Optional[str] = Field(None, alias="1")
    cvv2: Optional[str] = Field(None, alias="2")
    expire_date: Optional[str] = Field(None, alias="3")
    pin2: Optional[str] = Field(None, alias="4")

class GetCardTransferToken(BaleMethod):
    """RPC method `GetCardTransferToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetCardTransferToken"
    __returning__ = BaleObject

    peer_user_id: Optional[Any] = Field(None, alias="1")
    msg_rid: Optional[Any] = Field(None, alias="2")
    description: Optional[Any] = Field(None, alias="3")

class GetOTPToken(BaleMethod):
    """RPC method `GetOTPToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetOTPToken"
    __returning__ = BaleObject

    card_number_starting_six: Optional[str] = Field(None, alias="1")

class GetOTPTokenV2(BaleMethod):
    """RPC method `GetOTPTokenV2` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetOTPTokenV2"
    __returning__ = BaleObject

    message_peer: Optional[Any] = Field(None, alias="1")
    msg_rid: Optional[int] = Field(None, alias="2")
    msg_date: Optional[int] = Field(None, alias="3")
    peer_user_id: Optional[Any] = Field(None, alias="4")
    card_number_starting_six: Optional[str] = Field(None, alias="5")

class GetOrganizationPaymentToken(BaleMethod):
    """RPC method `GetOrganizationPaymentToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetOrganizationPaymentToken"
    __returning__ = BaleObject

    organization_id: Optional[str] = Field(None, alias="1")
    invoice_id: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")

class GetPSProxyPaymentToken(BaleMethod):
    """RPC method `GetPSProxyPaymentToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPSProxyPaymentToken"
    __returning__ = BaleObject

    payment_amount: Optional[int] = Field(None, alias="1")
    msg: Optional[Any] = Field(None, alias="2")
    description: Optional[Any] = Field(None, alias="3")

class GetPSProxyToken(BaleMethod):
    """RPC method `GetPSProxyToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPSProxyToken"
    __returning__ = BaleObject

class GetPayMoneyRequestToken(BaleMethod):
    """RPC method `GetPayMoneyRequestToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPayMoneyRequestToken"
    __returning__ = BaleObject

    message_peer: Optional[Any] = Field(None, alias="1")
    msg_rid: Optional[int] = Field(None, alias="2")
    msg_date: Optional[int] = Field(None, alias="3")
    recipient: Optional[int] = Field(None, alias="4")
    description: Optional[Any] = Field(None, alias="5")

class GetPaymentToken(BaleMethod):
    """RPC method `GetPaymentToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPaymentToken"
    __returning__ = BaleObject

    msg: Optional[Any] = Field(None, alias="1")
    description: Optional[Any] = Field(None, alias="2")
    amount: Optional[Any] = Field(None, alias="3")

class GetPayvandCard(BaleMethod):
    """RPC method `GetPayvandCard` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPayvandCard"
    __returning__ = BaleObject

    index: Optional[str] = Field(None, alias="1")

class GetPayvandCardList(BaleMethod):
    """RPC method `GetPayvandCardList` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetPayvandCardList"
    __returning__ = BaleObject

class GetRecentCharges(BaleMethod):
    """RPC method `GetRecentCharges` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetRecentCharges"
    __returning__ = BaleObject

class GetRemainToken(BaleMethod):
    """RPC method `GetRemainToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetRemainToken"
    __returning__ = BaleObject

    card_number_starting_six: Optional[str] = Field(None, alias="1")

class GetSadadPSPPaymentToken(BaleMethod):
    """RPC method `GetSadadPSPPaymentToken` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetSadadPSPPaymentToken"
    __returning__ = BaleObject

    msg: Optional[Any] = Field(None, alias="1")
    payment_amount: Optional[int] = Field(None, alias="2")
    description: Optional[Any] = Field(None, alias="3")

class GetTokenInvoice(BaleMethod):
    """RPC method `GetTokenInvoice` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GetTokenInvoice"
    __returning__ = BaleObject

    service: Optional[int] = Field(None, alias="1")

class GrantBankiAccess(BaleMethod):
    """RPC method `GrantBankiAccess` on service `Services.BANK`."""

    __service__ = Services.BANK.value
    __method__ = "GrantBankiAccess"
    __returning__ = BaleObject

    bot_: Optional[Any] = Field(None, alias="1")
    service_key: Optional[str] = Field(None, alias="2")

__all__ = (
    "BuyFastCharge",
    "GetCardRemain",
    "GetCardTransferToken",
    "GetOTPToken",
    "GetOTPTokenV2",
    "GetOrganizationPaymentToken",
    "GetPSProxyPaymentToken",
    "GetPSProxyToken",
    "GetPayMoneyRequestToken",
    "GetPaymentToken",
    "GetPayvandCard",
    "GetPayvandCardList",
    "GetRecentCharges",
    "GetRemainToken",
    "GetSadadPSPPaymentToken",
    "GetTokenInvoice",
    "GrantBankiAccess",
)
