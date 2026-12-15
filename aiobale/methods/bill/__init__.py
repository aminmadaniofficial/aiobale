from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CreateSavedBill(BaleMethod):
    """RPC method `CreateSavedBill` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "CreateSavedBill"
    __returning__ = BaleObject

    name: Optional[str] = Field(None, alias="1")
    bill_type: Optional[int] = Field(None, alias="2")
    bill_parameter: Optional[Any] = Field(None, alias="3")

class DeleteSavedBills(BaleMethod):
    """RPC method `DeleteSavedBills` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "DeleteSavedBills"
    __returning__ = BaleObject

    ids: Optional[List[int]] = Field(None, alias="1")

class GetBillHistory(BaleMethod):
    """RPC method `GetBillHistory` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "GetBillHistory"
    __returning__ = BaleObject

    count: Optional[int] = Field(None, alias="1")
    page: Optional[int] = Field(None, alias="2")

class GetBillMenu(BaleMethod):
    """RPC method `GetBillMenu` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "GetBillMenu"
    __returning__ = BaleObject

class GetSavedBills(BaleMethod):
    """RPC method `GetSavedBills` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "GetSavedBills"
    __returning__ = BaleObject

    count: Optional[int] = Field(None, alias="1")
    page: Optional[int] = Field(None, alias="2")

class InquiryBill(BaleMethod):
    """RPC method `InquiryBill` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "InquiryBill"
    __returning__ = BaleObject

    bill_type: Optional[int] = Field(None, alias="1")
    bill_parameters: Optional[Any] = Field(None, alias="2")

class PayBill(BaleMethod):
    """RPC method `PayBill` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "PayBill"
    __returning__ = BaleObject

    bill: Optional[Any] = Field(None, alias="1")

class RenameSavedBill(BaleMethod):
    """RPC method `RenameSavedBill` on service `Services.BILL`."""

    __service__ = Services.BILL.value
    __method__ = "RenameSavedBill"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")
    name: Optional[str] = Field(None, alias="2")

__all__ = (
    "CreateSavedBill",
    "DeleteSavedBills",
    "GetBillHistory",
    "GetBillMenu",
    "GetSavedBills",
    "InquiryBill",
    "PayBill",
    "RenameSavedBill",
)
