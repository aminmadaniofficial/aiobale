from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetMyUpvotes(BaleMethod):
    """RPC method `GetMyUpvotes` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "GetMyUpvotes"
    __returning__ = BaleObject

class GetSimilarPosts(BaleMethod):
    """RPC method `GetSimilarPosts` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "GetSimilarPosts"
    __returning__ = BaleObject

    message: Optional[Any] = Field(None, alias="1")
    load_more_state: Optional[Any] = Field(None, alias="2")

class LoadCategories(BaleMethod):
    """RPC method `LoadCategories` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "LoadCategories"
    __returning__ = BaleObject

class LoadCategoryFeedMessages(BaleMethod):
    """RPC method `LoadCategoryFeedMessages` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "LoadCategoryFeedMessages"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")
    load_more_state: Optional[Any] = Field(None, alias="2")

class LoadFeedMessages(BaleMethod):
    """RPC method `LoadFeedMessages` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "LoadFeedMessages"
    __returning__ = BaleObject

    load_more_state: Optional[Any] = Field(None, alias="2")

class LoadInternalFeedMessages(BaleMethod):
    """RPC method `LoadInternalFeedMessages` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "LoadInternalFeedMessages"
    __returning__ = BaleObject

    load_more_state: Optional[Any] = Field(None, alias="2")

class SetPostInterest(BaleMethod):
    """RPC method `SetPostInterest` on service `Services.MAGAZINE`."""

    __service__ = Services.MAGAZINE.value
    __method__ = "SetPostInterest"
    __returning__ = BaleObject

    message: Optional[Any] = Field(None, alias="1")
    interest: Optional[int] = Field(None, alias="2")

__all__ = (
    "GetMyUpvotes",
    "GetSimilarPosts",
    "LoadCategories",
    "LoadCategoryFeedMessages",
    "LoadFeedMessages",
    "LoadInternalFeedMessages",
    "SetPostInterest",
)
