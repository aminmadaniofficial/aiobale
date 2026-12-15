from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class CancelRequest(BaleMethod):
    """RPC method `CancelRequest` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "CancelRequest"
    __returning__ = BaleObject

    tracking_code: Optional[str] = Field(None, alias="1")

class GetBranchRequest(BaleMethod):
    """RPC method `GetBranchRequest` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "GetBranchRequest"
    __returning__ = BaleObject

    tracking_code: Optional[str] = Field(None, alias="1")

class GetMyIdentity(BaleMethod):
    """RPC method `GetMyIdentity` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "GetMyIdentity"
    __returning__ = BaleObject

class GetMyRole(BaleMethod):
    """RPC method `GetMyRole` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "GetMyRole"
    __returning__ = BaleObject

class GetSubmitPreview(BaleMethod):
    """RPC method `GetSubmitPreview` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "GetSubmitPreview"
    __returning__ = BaleObject

    branch_code: Optional[str] = Field(None, alias="1")
    service: Optional[int] = Field(None, alias="2")

class InquireCard(BaleMethod):
    """RPC method `InquireCard` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "InquireCard"
    __returning__ = BaleObject

    card_number: Optional[str] = Field(None, alias="1")
    role: Optional[int] = Field(None, alias="2")

class InquireIban(BaleMethod):
    """RPC method `InquireIban` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "InquireIban"
    __returning__ = BaleObject

    iban: Optional[str] = Field(None, alias="1")
    role: Optional[int] = Field(None, alias="2")

class ListBranchRequests(BaleMethod):
    """RPC method `ListBranchRequests` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "ListBranchRequests"
    __returning__ = BaleObject

    day: Optional[str] = Field(None, alias="1")
    status: Optional[int] = Field(None, alias="2")
    paging: Optional[Any] = Field(None, alias="3")

class ListMyRequests(BaleMethod):
    """RPC method `ListMyRequests` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "ListMyRequests"
    __returning__ = BaleObject

class MarkDone(BaleMethod):
    """RPC method `MarkDone` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "MarkDone"
    __returning__ = BaleObject

    tracking_code: Optional[str] = Field(None, alias="1")

class RecordPrint(BaleMethod):
    """RPC method `RecordPrint` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "RecordPrint"
    __returning__ = BaleObject

    tracking_code: Optional[str] = Field(None, alias="1")

class ResolveBranch(BaleMethod):
    """RPC method `ResolveBranch` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "ResolveBranch"
    __returning__ = BaleObject

    branch_code: Optional[str] = Field(None, alias="1")

class SearchBranchRequests(BaleMethod):
    """RPC method `SearchBranchRequests` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "SearchBranchRequests"
    __returning__ = BaleObject

    query: Optional[str] = Field(None, alias="1")

class SubmitRequest(BaleMethod):
    """RPC method `SubmitRequest` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "SubmitRequest"
    __returning__ = BaleObject

    idempotency_key: Optional[str] = Field(None, alias="1")
    branch_code: Optional[str] = Field(None, alias="2")
    service: Optional[int] = Field(None, alias="3")
    cash_deposit: Optional[Any] = Field(None, alias="4")
    cheque_collection: Optional[Any] = Field(None, alias="5")
    satna: Optional[Any] = Field(None, alias="6")
    card_withdrawal: Optional[Any] = Field(None, alias="7")
    account_withdrawal: Optional[Any] = Field(None, alias="8")
    account_card_services: Optional[Any] = Field(None, alias="9")

class VerifyIdentity(BaleMethod):
    """RPC method `VerifyIdentity` on service `Services.SHOBEYAR`."""

    __service__ = Services.SHOBEYAR.value
    __method__ = "VerifyIdentity"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")
    birth_date: Optional[str] = Field(None, alias="2")

__all__ = (
    "CancelRequest",
    "GetBranchRequest",
    "GetMyIdentity",
    "GetMyRole",
    "GetSubmitPreview",
    "InquireCard",
    "InquireIban",
    "ListBranchRequests",
    "ListMyRequests",
    "MarkDone",
    "RecordPrint",
    "ResolveBranch",
    "SearchBranchRequests",
    "SubmitRequest",
    "VerifyIdentity",
)
