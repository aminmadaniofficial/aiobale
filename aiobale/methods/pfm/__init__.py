from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddDetailToTransaction(BaleMethod):
    """RPC method `AddDetailToTransaction` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "AddDetailToTransaction"
    __returning__ = BaleObject

    id: Optional[Any] = Field(None, alias="1")
    detail: Optional[str] = Field(None, alias="2")

class AddTransactionTags(BaleMethod):
    """RPC method `AddTransactionTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "AddTransactionTags"
    __returning__ = BaleObject

    id: Optional[Any] = Field(None, alias="1")
    tags: Optional[List[Any]] = Field(None, alias="2")

class AddUserTags(BaleMethod):
    """RPC method `AddUserTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "AddUserTags"
    __returning__ = BaleObject

    tags: Optional[List[Any]] = Field(None, alias="1")

class FilterTaggedTransactions(BaleMethod):
    """RPC method `FilterTaggedTransactions` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "FilterTaggedTransactions"
    __returning__ = BaleObject

    ids: Optional[List[Any]] = Field(None, alias="1")

class GetSubTransactions(BaleMethod):
    """RPC method `GetSubTransactions` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "GetSubTransactions"
    __returning__ = BaleObject

    transaction_id: Optional[Any] = Field(None, alias="1")

class GetTransactionTags(BaleMethod):
    """RPC method `GetTransactionTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "GetTransactionTags"
    __returning__ = BaleObject

    id: Optional[Any] = Field(None, alias="1")

class GetUserAccounts(BaleMethod):
    """RPC method `GetUserAccounts` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "GetUserAccounts"
    __returning__ = BaleObject

class GetUserTags(BaleMethod):
    """RPC method `GetUserTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "GetUserTags"
    __returning__ = BaleObject

    get_user_tag_type: Optional[int] = Field(None, alias="1")

class LoadTransactions(BaleMethod):
    """RPC method `LoadTransactions` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "LoadTransactions"
    __returning__ = BaleObject

    account_number: Optional[int] = Field(None, alias="1")
    start_date: Optional[Any] = Field(None, alias="2")
    end_date: Optional[Any] = Field(None, alias="3")
    transaction_type: Optional[int] = Field(None, alias="4")
    label: Optional[List[Any]] = Field(None, alias="5")
    limit: Optional[int] = Field(None, alias="6")
    load_more_state: Optional[Any] = Field(None, alias="7")
    load_mode: Optional[int] = Field(None, alias="8")
    user_tag_type: Optional[int] = Field(None, alias="9")

class LoadTransactionsByIDs(BaleMethod):
    """RPC method `LoadTransactionsByIDs` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "LoadTransactionsByIDs"
    __returning__ = BaleObject

    transaction_ids: Optional[List[Any]] = Field(None, alias="1")

class RemoveTransaction(BaleMethod):
    """RPC method `RemoveTransaction` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "RemoveTransaction"
    __returning__ = BaleObject

    transaction_ids: Optional[List[Any]] = Field(None, alias="1")

class RemoveTransactionTags(BaleMethod):
    """RPC method `RemoveTransactionTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "RemoveTransactionTags"
    __returning__ = BaleObject

    id: Optional[Any] = Field(None, alias="1")
    tags: Optional[List[Any]] = Field(None, alias="2")

class RemoveUserTags(BaleMethod):
    """RPC method `RemoveUserTags` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "RemoveUserTags"
    __returning__ = BaleObject

    tags: Optional[List[Any]] = Field(None, alias="1")

class ReviveTransaction(BaleMethod):
    """RPC method `ReviveTransaction` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "ReviveTransaction"
    __returning__ = BaleObject

    transaction_id: Optional[Any] = Field(None, alias="1")

class SplitTransaction(BaleMethod):
    """RPC method `SplitTransaction` on service `Services.PFM`."""

    __service__ = Services.PFM.value
    __method__ = "SplitTransaction"
    __returning__ = BaleObject

    transaction_id: Optional[Any] = Field(None, alias="1")
    units: Optional[List[Any]] = Field(None, alias="2")

__all__ = (
    "AddDetailToTransaction",
    "AddTransactionTags",
    "AddUserTags",
    "FilterTaggedTransactions",
    "GetSubTransactions",
    "GetTransactionTags",
    "GetUserAccounts",
    "GetUserTags",
    "LoadTransactions",
    "LoadTransactionsByIDs",
    "RemoveTransaction",
    "RemoveTransactionTags",
    "RemoveUserTags",
    "ReviveTransaction",
    "SplitTransaction",
)
