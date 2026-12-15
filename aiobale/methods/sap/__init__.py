from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddDestinationCards(BaleMethod):
    """RPC method `AddDestinationCards` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "AddDestinationCards"
    __returning__ = BaleObject

    cards: Optional[List[Any]] = Field(None, alias="1")

class AddNewCards(BaleMethod):
    """RPC method `AddNewCards` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "AddNewCards"
    __returning__ = BaleObject

    card_info: Optional[List[Any]] = Field(None, alias="1")

class DeliverOtp(BaleMethod):
    """RPC method `DeliverOtp` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "DeliverOtp"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")
    destination_pan: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    access_address: Optional[str] = Field(None, alias="4")
    approval_code: Optional[str] = Field(None, alias="5")

class EditCardExpirationDate(BaleMethod):
    """RPC method `EditCardExpirationDate` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "EditCardExpirationDate"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")
    card_exp_date: Optional[Any] = Field(None, alias="2")

class EnrollNewCard(BaleMethod):
    """RPC method `EnrollNewCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "EnrollNewCard"
    __returning__ = BaleObject

    origin: Optional[Any] = Field(None, alias="1")

class GetCardInfo(BaleMethod):
    """RPC method `GetCardInfo` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "GetCardInfo"
    __returning__ = BaleObject

    transaction_id: Optional[str] = Field(None, alias="1")
    card_info: Optional[Any] = Field(None, alias="2")
    card_id: Optional[Any] = Field(None, alias="3")

class GetCards(BaleMethod):
    """RPC method `GetCards` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "GetCards"
    __returning__ = BaleObject

class GetDefaultCard(BaleMethod):
    """RPC method `GetDefaultCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "GetDefaultCard"
    __returning__ = BaleObject

class GetDestinationCardInfo(BaleMethod):
    """RPC method `GetDestinationCardInfo` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "GetDestinationCardInfo"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")
    destination_pan: Optional[str] = Field(None, alias="2")
    amount: Optional[int] = Field(None, alias="3")
    source_address: Optional[str] = Field(None, alias="4")
    localize: Optional[int] = Field(None, alias="5")
    target_user_id: Optional[Any] = Field(None, alias="6")
    message_data: Optional[Any] = Field(None, alias="7")

class GetDestinationCards(BaleMethod):
    """RPC method `GetDestinationCards` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "GetDestinationCards"
    __returning__ = BaleObject

class ReactivateApp(BaleMethod):
    """RPC method `ReactivateApp` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "ReactivateApp"
    __returning__ = BaleObject

class RemoveCard(BaleMethod):
    """RPC method `RemoveCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "RemoveCard"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")

class RemoveDefaultCard(BaleMethod):
    """RPC method `RemoveDefaultCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "RemoveDefaultCard"
    __returning__ = BaleObject

class RemoveDestinationCards(BaleMethod):
    """RPC method `RemoveDestinationCards` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "RemoveDestinationCards"
    __returning__ = BaleObject

    ids: Optional[List[str]] = Field(None, alias="1")

class SetDefaultCard(BaleMethod):
    """RPC method `SetDefaultCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "SetDefaultCard"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")

class TransferMoneyByCard(BaleMethod):
    """RPC method `TransferMoneyByCard` on service `Services.SAP`."""

    __service__ = Services.SAP.value
    __method__ = "TransferMoneyByCard"
    __returning__ = BaleObject

    card_id: Optional[str] = Field(None, alias="1")
    transfer_code: Optional[int] = Field(None, alias="2")
    destination_pan: Optional[str] = Field(None, alias="3")
    amount: Optional[int] = Field(None, alias="4")
    pin: Optional[str] = Field(None, alias="5")
    cvv2: Optional[str] = Field(None, alias="6")
    expiry_date: Optional[str] = Field(None, alias="7")
    source_address: Optional[str] = Field(None, alias="8")
    localize: Optional[int] = Field(None, alias="9")
    approval_code: Optional[str] = Field(None, alias="10")
    encrypted_transfer_info: Optional[Any] = Field(None, alias="11")
    message_data: Optional[Any] = Field(None, alias="12")
    target_user_id: Optional[Any] = Field(None, alias="13")
    description: Optional[Any] = Field(None, alias="14")
    ramz_token: Optional[Any] = Field(None, alias="15")

__all__ = (
    "AddDestinationCards",
    "AddNewCards",
    "DeliverOtp",
    "EditCardExpirationDate",
    "EnrollNewCard",
    "GetCardInfo",
    "GetCards",
    "GetDefaultCard",
    "GetDestinationCardInfo",
    "GetDestinationCards",
    "ReactivateApp",
    "RemoveCard",
    "RemoveDefaultCard",
    "RemoveDestinationCards",
    "SetDefaultCard",
    "TransferMoneyByCard",
)
