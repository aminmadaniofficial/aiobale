from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CashOut(BaleMethod):
    """RPC method `CashOut` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CashOut"
    __returning__ = BaleObject

    request_id: Optional[str] = Field(None, alias="1")
    token: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    account: Optional[Any] = Field(None, alias="4")
    pan: Optional[Any] = Field(None, alias="5")
    iban: Optional[Any] = Field(None, alias="6")

class Charge(BaleMethod):
    """RPC method `Charge` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "Charge"
    __returning__ = BaleObject

    payment_token: Optional[str] = Field(None, alias="1")
    reference_no: Optional[int] = Field(None, alias="2")

class CheckChargePermission(BaleMethod):
    """RPC method `CheckChargePermission` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CheckChargePermission"
    __returning__ = BaleObject

    payment_token: Optional[str] = Field(None, alias="1")

class CreateKifpool(BaleMethod):
    """RPC method `CreateKifpool` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CreateKifpool"
    __returning__ = BaleObject

    national_id: Optional[Any] = Field(None, alias="1")

class CryptoCashOut(BaleMethod):
    """RPC method `CryptoCashOut` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CryptoCashOut"
    __returning__ = BaleObject

    request_id: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    account: Optional[Any] = Field(None, alias="3")
    pan: Optional[Any] = Field(None, alias="4")
    pocket_type: Optional[int] = Field(None, alias="5")
    is_merchant: Optional[Any] = Field(None, alias="6")

class CryptoInvoice(BaleMethod):
    """RPC method `CryptoInvoice` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CryptoInvoice"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    page_size: Optional[int] = Field(None, alias="2")
    page_number: Optional[int] = Field(None, alias="3")

class CryptoPurchase(BaleMethod):
    """RPC method `CryptoPurchase` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CryptoPurchase"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    src_token: Optional[str] = Field(None, alias="2")
    dst_token: Optional[str] = Field(None, alias="3")
    description: Optional[str] = Field(None, alias="4")
    terminal_id: Optional[str] = Field(None, alias="5")
    borna_trx_id: Optional[str] = Field(None, alias="6")

class CryptoRefund(BaleMethod):
    """RPC method `CryptoRefund` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CryptoRefund"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    approval_code: Optional[int] = Field(None, alias="3")
    trx_ref_src: Optional[str] = Field(None, alias="4")

class CryptoTransfer(BaleMethod):
    """RPC method `CryptoTransfer` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "CryptoTransfer"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    src_token: Optional[str] = Field(None, alias="2")
    dst_token: Optional[str] = Field(None, alias="3")
    description: Optional[Any] = Field(None, alias="4")
    dst_phone_no: Optional[Any] = Field(None, alias="5")

class FeeInquiry(BaleMethod):
    """RPC method `FeeInquiry` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "FeeInquiry"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    transaction_type: Optional[Any] = Field(None, alias="2")
    pocket_type: Optional[int] = Field(None, alias="3")

class GetChargePaymentToken(BaleMethod):
    """RPC method `GetChargePaymentToken` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetChargePaymentToken"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    callback_type: Optional[int] = Field(None, alias="3")

class GetCredit(BaleMethod):
    """RPC method `GetCredit` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetCredit"
    __returning__ = BaleObject

class GetCryptoChargePaymentToken(BaleMethod):
    """RPC method `GetCryptoChargePaymentToken` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetCryptoChargePaymentToken"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    receiver_id: Optional[str] = Field(None, alias="3")

class GetCryptoWallets(BaleMethod):
    """RPC method `GetCryptoWallets` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetCryptoWallets"
    __returning__ = BaleObject

class GetKifpoolOwner(BaleMethod):
    """RPC method `GetKifpoolOwner` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetKifpoolOwner"
    __returning__ = BaleObject

    wallet_token: Optional[str] = Field(None, alias="1")

class GetKifpoolPointBalance(BaleMethod):
    """RPC method `GetKifpoolPointBalance` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetKifpoolPointBalance"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")

class GetKifpoolPointDetails(BaleMethod):
    """RPC method `GetKifpoolPointDetails` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetKifpoolPointDetails"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    count: Optional[int] = Field(None, alias="2")
    page: Optional[int] = Field(None, alias="3")

class GetKifpoolPointSummery(BaleMethod):
    """RPC method `GetKifpoolPointSummery` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetKifpoolPointSummery"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")

class GetKifpoolTransactionPoint(BaleMethod):
    """RPC method `GetKifpoolTransactionPoint` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "GetKifpoolTransactionPoint"
    __returning__ = BaleObject

    transaction_id: Optional[int] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")

class Invoice(BaleMethod):
    """RPC method `Invoice` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "Invoice"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    page_size: Optional[int] = Field(None, alias="2")
    page_number: Optional[int] = Field(None, alias="3")

class PayForMessage(BaleMethod):
    """RPC method `PayForMessage` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "PayForMessage"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    charge_amount: Optional[int] = Field(None, alias="2")
    message: Optional[Any] = Field(None, alias="3")

class Purchase(BaleMethod):
    """RPC method `Purchase` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "Purchase"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    dst_token: Optional[str] = Field(None, alias="2")
    src_token: Optional[str] = Field(None, alias="3")
    description: Optional[str] = Field(None, alias="4")
    use_credit: Optional[Any] = Field(None, alias="5")
    coupon_id: Optional[Any] = Field(None, alias="6")
    terminal_no: Optional[Any] = Field(None, alias="7")
    stan: Optional[Any] = Field(None, alias="8")

class PurchaseMessage(BaleMethod):
    """RPC method `PurchaseMessage` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "PurchaseMessage"
    __returning__ = BaleObject

    history_id: Optional[Any] = Field(None, alias="2")
    amount: Optional[Any] = Field(None, alias="3")
    description: Optional[Any] = Field(None, alias="4")

class PurchaseMessageWithCharge(BaleMethod):
    """RPC method `PurchaseMessageWithCharge` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "PurchaseMessageWithCharge"
    __returning__ = BaleObject

    history_id: Optional[Any] = Field(None, alias="2")
    amount: Optional[Any] = Field(None, alias="3")
    description: Optional[Any] = Field(None, alias="4")
    charge_amount: Optional[int] = Field(None, alias="5")

class PurchaseWithCharge(BaleMethod):
    """RPC method `PurchaseWithCharge` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "PurchaseWithCharge"
    __returning__ = BaleObject

    amount: Optional[int] = Field(None, alias="1")
    dst_token: Optional[str] = Field(None, alias="2")
    src_token: Optional[str] = Field(None, alias="3")
    description: Optional[str] = Field(None, alias="4")
    charge_amount: Optional[int] = Field(None, alias="5")
    use_credit: Optional[Any] = Field(None, alias="6")
    coupon_id: Optional[Any] = Field(None, alias="7")
    terminal_no: Optional[Any] = Field(None, alias="8")
    stan: Optional[Any] = Field(None, alias="9")

class Transfer(BaleMethod):
    """RPC method `Transfer` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "Transfer"
    __returning__ = BaleObject

    source_token: Optional[str] = Field(None, alias="1")
    destination_token: Optional[Any] = Field(None, alias="2")
    destination_phone: Optional[Any] = Field(None, alias="3")
    destination_userid: Optional[Any] = Field(None, alias="4")
    amount: Optional[int] = Field(None, alias="5")
    description: Optional[Any] = Field(None, alias="6")

class UpgradeKifpool(BaleMethod):
    """RPC method `UpgradeKifpool` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "UpgradeKifpool"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    national_id: Optional[Any] = Field(None, alias="2")
    card_no: Optional[Any] = Field(None, alias="3")
    account_no: Optional[Any] = Field(None, alias="4")
    remain_reference_number: Optional[str] = Field(None, alias="5")

class VerifyCashOutKifpool(BaleMethod):
    """RPC method `VerifyCashOutKifpool` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "VerifyCashOutKifpool"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")

class VerifyPurchaseMessage(BaleMethod):
    """RPC method `VerifyPurchaseMessage` on service `Services.KIFPOOL`."""

    __service__ = Services.KIFPOOL.value
    __method__ = "VerifyPurchaseMessage"
    __returning__ = BaleObject

    history_id: Optional[Any] = Field(None, alias="1")

__all__ = (
    "CashOut",
    "Charge",
    "CheckChargePermission",
    "CreateKifpool",
    "CryptoCashOut",
    "CryptoInvoice",
    "CryptoPurchase",
    "CryptoRefund",
    "CryptoTransfer",
    "FeeInquiry",
    "GetChargePaymentToken",
    "GetCredit",
    "GetCryptoChargePaymentToken",
    "GetCryptoWallets",
    "GetKifpoolOwner",
    "GetKifpoolPointBalance",
    "GetKifpoolPointDetails",
    "GetKifpoolPointSummery",
    "GetKifpoolTransactionPoint",
    "Invoice",
    "PayForMessage",
    "Purchase",
    "PurchaseMessage",
    "PurchaseMessageWithCharge",
    "PurchaseWithCharge",
    "Transfer",
    "UpgradeKifpool",
    "VerifyCashOutKifpool",
    "VerifyPurchaseMessage",
)
