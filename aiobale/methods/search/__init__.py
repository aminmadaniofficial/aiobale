from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetChannelTopHashtags(BaleMethod):
    """RPC method `GetChannelTopHashtags` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "GetChannelTopHashtags"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class RecommendPeer(BaleMethod):
    """RPC method `RecommendPeer` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "RecommendPeer"
    __returning__ = BaleObject

    ex_peer_type: Optional[int] = Field(None, alias="1")

class SearchContent(BaleMethod):
    """RPC method `SearchContent` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchContent"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    content_type: Optional[int] = Field(None, alias="2")
    load_more_state: Optional[Any] = Field(None, alias="3")

class SearchDialog(BaleMethod):
    """RPC method `SearchDialog` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchDialog"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")

class SearchMarket(BaleMethod):
    """RPC method `SearchMarket` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMarket"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    with_category: Optional[Any] = Field(None, alias="2")
    load_more_state: Optional[Any] = Field(None, alias="3")

class SearchMarketPopular(BaleMethod):
    """RPC method `SearchMarketPopular` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMarketPopular"
    __returning__ = BaleObject

class SearchMedia(BaleMethod):
    """RPC method `SearchMedia` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMedia"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    date: Optional[Any] = Field(None, alias="2")
    optimizations: Optional[List[int]] = Field(None, alias="3")
    load_mode: Optional[int] = Field(None, alias="4")

class SearchMembers(BaleMethod):
    """RPC method `SearchMembers` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMembers"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    ex_peer: Optional[Any] = Field(None, alias="2")
    load_more_state: Optional[Any] = Field(None, alias="3")
    users: Optional[List[Any]] = Field(None, alias="4")

class SearchMessageMore(BaleMethod):
    """RPC method `SearchMessageMore` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMessageMore"
    __returning__ = BaleObject

    load_more_state: Optional[Any] = Field(None, alias="1")
    query: Optional[Any] = Field(None, alias="2")
    optimizations: Optional[List[int]] = Field(None, alias="3")

class SearchMessages(BaleMethod):
    """RPC method `SearchMessages` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchMessages"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    optimizations: Optional[List[int]] = Field(None, alias="2")

class SearchPeer(BaleMethod):
    """RPC method `SearchPeer` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchPeer"
    __returning__ = BaleObject

    query: Optional[List[Any]] = Field(None, alias="1")
    optimizations: Optional[List[int]] = Field(None, alias="2")

class SearchProduct(BaleMethod):
    """RPC method `SearchProduct` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchProduct"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    load_more_state: Optional[Any] = Field(None, alias="2")

class SearchPublicContent(BaleMethod):
    """RPC method `SearchPublicContent` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "SearchPublicContent"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    content_type: Optional[int] = Field(None, alias="2")
    load_more_state: Optional[Any] = Field(None, alias="3")

class UpdateSearchContentClick(BaleMethod):
    """RPC method `UpdateSearchContentClick` on service `Services.SEARCH`."""

    __service__ = Services.SEARCH.value
    __method__ = "UpdateSearchContentClick"
    __returning__ = BaleObject

    message_id: Optional[Any] = Field(None, alias="1")
    search_tab: Optional[int] = Field(None, alias="2")

__all__ = (
    "GetChannelTopHashtags",
    "RecommendPeer",
    "SearchContent",
    "SearchDialog",
    "SearchMarket",
    "SearchMarketPopular",
    "SearchMedia",
    "SearchMembers",
    "SearchMessageMore",
    "SearchMessages",
    "SearchPeer",
    "SearchProduct",
    "SearchPublicContent",
    "UpdateSearchContentClick",
)
