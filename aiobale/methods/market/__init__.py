from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AcceptCampaignMarket(BaleMethod):
    """RPC method `AcceptCampaignMarket` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "AcceptCampaignMarket"
    __returning__ = BaleObject

    market_id: Optional[int] = Field(None, alias="1")
    is_permanent: Optional[bool] = Field(None, alias="2")

class AcceptMarketJoinRequest(BaleMethod):
    """RPC method `AcceptMarketJoinRequest` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "AcceptMarketJoinRequest"
    __returning__ = BaleObject

    market_peer_id: Optional[int] = Field(None, alias="1")
    request_id: Optional[int] = Field(None, alias="2")
    display_name: Optional[str] = Field(None, alias="3")
    category_id: Optional[int] = Field(None, alias="4")

class CreateMarketJoinRequest(BaleMethod):
    """RPC method `CreateMarketJoinRequest` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "CreateMarketJoinRequest"
    __returning__ = BaleObject

    market_peer_id: Optional[int] = Field(None, alias="1")
    display_name: Optional[str] = Field(None, alias="2")
    category_id: Optional[int] = Field(None, alias="3")
    tag_ids: Optional[List[int]] = Field(None, alias="4")

class CreateTag(BaleMethod):
    """RPC method `CreateTag` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "CreateTag"
    __returning__ = BaleObject

    title: Optional[str] = Field(None, alias="1")
    category_id: Optional[int] = Field(None, alias="2")

class GetCategoriesList(BaleMethod):
    """RPC method `GetCategoriesList` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetCategoriesList"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")
    level: Optional[Any] = Field(None, alias="2")
    include_sample_markets: Optional[Any] = Field(None, alias="3")
    version: Optional[Any] = Field(None, alias="4")

class GetCategoryMarkets(BaleMethod):
    """RPC method `GetCategoryMarkets` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetCategoryMarkets"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")
    pagination: Optional[Any] = Field(None, alias="2")
    version: Optional[int] = Field(None, alias="3")

class GetCategoryProducts(BaleMethod):
    """RPC method `GetCategoryProducts` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetCategoryProducts"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")
    pagination: Optional[Any] = Field(None, alias="2")
    version: Optional[int] = Field(None, alias="3")

class GetIndexedProducts(BaleMethod):
    """RPC method `GetIndexedProducts` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetIndexedProducts"
    __returning__ = BaleObject

    start_date: Optional[int] = Field(None, alias="1")
    end_date: Optional[int] = Field(None, alias="2")
    category_id: Optional[int] = Field(None, alias="3")

class GetMarket(BaleMethod):
    """RPC method `GetMarket` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetMarket"
    __returning__ = BaleObject

    peer_id: Optional[int] = Field(None, alias="1")
    nick_name: Optional[str] = Field(None, alias="2")

class GetMarketJoinRequests(BaleMethod):
    """RPC method `GetMarketJoinRequests` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetMarketJoinRequests"
    __returning__ = BaleObject

class GetMarketsPendingJoinRequest(BaleMethod):
    """RPC method `GetMarketsPendingJoinRequest` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetMarketsPendingJoinRequest"
    __returning__ = BaleObject

class GetNumberOfSales(BaleMethod):
    """RPC method `GetNumberOfSales` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetNumberOfSales"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetOnboardingStatus(BaleMethod):
    """RPC method `GetOnboardingStatus` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetOnboardingStatus"
    __returning__ = BaleObject

class GetPendingCampaignMarkets(BaleMethod):
    """RPC method `GetPendingCampaignMarkets` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetPendingCampaignMarkets"
    __returning__ = BaleObject

class GetStores(BaleMethod):
    """RPC method `GetStores` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetStores"
    __returning__ = BaleObject

    version: Optional[int] = Field(None, alias="1")

class GetTags(BaleMethod):
    """RPC method `GetTags` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetTags"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")

class GetTopMarkets(BaleMethod):
    """RPC method `GetTopMarkets` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetTopMarkets"
    __returning__ = BaleObject

    rating_type: Optional[int] = Field(None, alias="1")
    pagination: Optional[Any] = Field(None, alias="2")

class GetYaldaStores(BaleMethod):
    """RPC method `GetYaldaStores` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "GetYaldaStores"
    __returning__ = BaleObject

    version: Optional[int] = Field(None, alias="1")

class RejectCampaignMarket(BaleMethod):
    """RPC method `RejectCampaignMarket` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "RejectCampaignMarket"
    __returning__ = BaleObject

    market_id: Optional[int] = Field(None, alias="1")
    is_permanent: Optional[bool] = Field(None, alias="2")

class RejectMarketJoinRequest(BaleMethod):
    """RPC method `RejectMarketJoinRequest` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "RejectMarketJoinRequest"
    __returning__ = BaleObject

    market_peer_id: Optional[int] = Field(None, alias="1")
    reject_cause: Optional[int] = Field(None, alias="2")
    request_id: Optional[int] = Field(None, alias="3")

class SetGenericDeepLinks(BaleMethod):
    """RPC method `SetGenericDeepLinks` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "SetGenericDeepLinks"
    __returning__ = BaleObject

    links: Optional[List[Any]] = Field(None, alias="1")

class SetMarketBanners(BaleMethod):
    """RPC method `SetMarketBanners` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "SetMarketBanners"
    __returning__ = BaleObject

    banners: Optional[List[Any]] = Field(None, alias="1")

class SetOnboardingData(BaleMethod):
    """RPC method `SetOnboardingData` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "SetOnboardingData"
    __returning__ = BaleObject

    category_ids: Optional[List[int]] = Field(None, alias="1")
    gender: Optional[int] = Field(None, alias="2")
    is_skipped: Optional[Any] = Field(None, alias="3")

class SetPopularSearches(BaleMethod):
    """RPC method `SetPopularSearches` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "SetPopularSearches"
    __returning__ = BaleObject

    items: Optional[List[Any]] = Field(None, alias="1")

class SubmitMarketFeedback(BaleMethod):
    """RPC method `SubmitMarketFeedback` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "SubmitMarketFeedback"
    __returning__ = BaleObject

    rate: Optional[int] = Field(None, alias="1")
    user_opinion: Optional[Any] = Field(None, alias="2")
    client_version: Optional[Any] = Field(None, alias="3")

class UpdateMarketInfo(BaleMethod):
    """RPC method `UpdateMarketInfo` on service `Services.MARKET`."""

    __service__ = Services.MARKET.value
    __method__ = "UpdateMarketInfo"
    __returning__ = BaleObject

    peer_id: Optional[int] = Field(None, alias="1")
    display_name: Optional[Any] = Field(None, alias="2")
    primary_category_id: Optional[Any] = Field(None, alias="3")
    is_banned: Optional[Any] = Field(None, alias="4")
    is_active: Optional[Any] = Field(None, alias="5")

__all__ = (
    "AcceptCampaignMarket",
    "AcceptMarketJoinRequest",
    "CreateMarketJoinRequest",
    "CreateTag",
    "GetCategoriesList",
    "GetCategoryMarkets",
    "GetCategoryProducts",
    "GetIndexedProducts",
    "GetMarket",
    "GetMarketJoinRequests",
    "GetMarketsPendingJoinRequest",
    "GetNumberOfSales",
    "GetOnboardingStatus",
    "GetPendingCampaignMarkets",
    "GetStores",
    "GetTags",
    "GetTopMarkets",
    "GetYaldaStores",
    "RejectCampaignMarket",
    "RejectMarketJoinRequest",
    "SetGenericDeepLinks",
    "SetMarketBanners",
    "SetOnboardingData",
    "SetPopularSearches",
    "SubmitMarketFeedback",
    "UpdateMarketInfo",
)
