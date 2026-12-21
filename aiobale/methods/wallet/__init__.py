"""
NOTE: Live smoke-tested on next-ws.bale.ai (2026-12-21):
`GetMyWallets` and `GetWalletContracts` returned `grpc_status=12 (UNIMPLEMENTED)`.
"""

from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ActivateWallet(BaleMethod):
    """RPC method `ActivateWallet` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "ActivateWallet"
    __returning__ = BaleObject

    national_id: Optional[str] = Field(None, alias="1")
    is_auto_activated: Optional[Any] = Field(None, alias="2")

class CashOutFromWallet(BaleMethod):
    """RPC method `CashOutFromWallet` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "CashOutFromWallet"
    __returning__ = BaleObject

    token: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")

class GetMoneyRequestPaymentTokenByCard(BaleMethod):
    """RPC method `GetMoneyRequestPaymentTokenByCard` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetMoneyRequestPaymentTokenByCard"
    __returning__ = BaleObject

    msg: Optional[Any] = Field(None, alias="1")
    amount: Optional[Any] = Field(None, alias="2")
    regarding: Optional[Any] = Field(None, alias="3")

class GetMyWallets(BaleMethod):
    """RPC method `GetMyWallets` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetMyWallets"
    __returning__ = BaleObject

class GetPaymentTokenByCard(BaleMethod):
    """RPC method `GetPaymentTokenByCard` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetPaymentTokenByCard"
    __returning__ = BaleObject

    target_wallet: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")
    regarding: Optional[Any] = Field(None, alias="3")

class GetWalletChargeToken(BaleMethod):
    """RPC method `GetWalletChargeToken` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetWalletChargeToken"
    __returning__ = BaleObject

    wallet_id: Optional[str] = Field(None, alias="1")
    amount: Optional[int] = Field(None, alias="2")

class GetWalletContracts(BaleMethod):
    """RPC method `GetWalletContracts` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetWalletContracts"
    __returning__ = BaleObject

class GetWalletInvoice(BaleMethod):
    """RPC method `GetWalletInvoice` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "GetWalletInvoice"
    __returning__ = BaleObject

    wallet_id: Optional[str] = Field(None, alias="1")
    page_number: Optional[Any] = Field(None, alias="2")

class PayByWallet(BaleMethod):
    """RPC method `PayByWallet` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "PayByWallet"
    __returning__ = BaleObject

    source_wallet: Optional[str] = Field(None, alias="1")
    target_wallet: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    currency: Optional[int] = Field(None, alias="4")
    regarding: Optional[Any] = Field(None, alias="5")

class PayMoneyRequestByWallet(BaleMethod):
    """RPC method `PayMoneyRequestByWallet` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "PayMoneyRequestByWallet"
    __returning__ = BaleObject

    source_wallet_id: Optional[str] = Field(None, alias="1")
    msg: Optional[Any] = Field(None, alias="2")
    amount: Optional[Any] = Field(None, alias="3")
    regarding: Optional[Any] = Field(None, alias="4")

class VerifyCashOut(BaleMethod):
    """RPC method `VerifyCashOut` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "VerifyCashOut"
    __returning__ = BaleObject

    wallet_id: Optional[str] = Field(None, alias="1")
    account_no: Optional[str] = Field(None, alias="2")
    national_id: Optional[str] = Field(None, alias="3")

class VerifyPeer(BaleMethod):
    """RPC method `VerifyPeer` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "VerifyPeer"
    __returning__ = BaleObject

    target_peer: Optional[Any] = Field(None, alias="1")

class VerifyQRCode(BaleMethod):
    """RPC method `VerifyQRCode` on service `Services.WALLET`."""

    __service__ = Services.WALLET.value
    __method__ = "VerifyQRCode"
    __returning__ = BaleObject

    target_wallet_id: Optional[str] = Field(None, alias="1")

__all__ = (
    "ActivateWallet",
    "CashOutFromWallet",
    "GetMoneyRequestPaymentTokenByCard",
    "GetMyWallets",
    "GetPaymentTokenByCard",
    "GetWalletChargeToken",
    "GetWalletContracts",
    "GetWalletInvoice",
    "PayByWallet",
    "PayMoneyRequestByWallet",
    "VerifyCashOut",
    "VerifyPeer",
    "VerifyQRCode",
)
