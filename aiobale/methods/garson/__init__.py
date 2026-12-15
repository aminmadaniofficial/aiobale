from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class EditCustomServices(BaleMethod):
    """RPC method `EditCustomServices` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "EditCustomServices"
    __returning__ = BaleObject

    items: Optional[List[int]] = Field(None, alias="1")

class GetAdvertisementBot(BaleMethod):
    """RPC method `GetAdvertisementBot` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetAdvertisementBot"
    __returning__ = BaleObject

class GetBotBanners(BaleMethod):
    """RPC method `GetBotBanners` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetBotBanners"
    __returning__ = BaleObject

class GetBotsByCategory(BaleMethod):
    """RPC method `GetBotsByCategory` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetBotsByCategory"
    __returning__ = BaleObject

    category_id: Optional[int] = Field(None, alias="1")
    pagination: Optional[Any] = Field(None, alias="2")

class GetCategorizedBots(BaleMethod):
    """RPC method `GetCategorizedBots` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetCategorizedBots"
    __returning__ = BaleObject

class GetCustomServices(BaleMethod):
    """RPC method `GetCustomServices` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetCustomServices"
    __returning__ = BaleObject

class GetRecommendedBots(BaleMethod):
    """RPC method `GetRecommendedBots` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetRecommendedBots"
    __returning__ = BaleObject

    bot_id: Optional[int] = Field(None, alias="1")
    pagination: Optional[Any] = Field(None, alias="2")

class GetRecommendedServices(BaleMethod):
    """RPC method `GetRecommendedServices` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetRecommendedServices"
    __returning__ = BaleObject

class GetServices(BaleMethod):
    """RPC method `GetServices` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetServices"
    __returning__ = BaleObject

    version: Optional[int] = Field(None, alias="1")

class GetTrendBots(BaleMethod):
    """RPC method `GetTrendBots` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetTrendBots"
    __returning__ = BaleObject

class GetUserRepeatedBots(BaleMethod):
    """RPC method `GetUserRepeatedBots` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "GetUserRepeatedBots"
    __returning__ = BaleObject

class SearchServices(BaleMethod):
    """RPC method `SearchServices` on service `Services.GARSON`."""

    __service__ = Services.GARSON.value
    __method__ = "SearchServices"
    __returning__ = BaleObject

    query: Optional[Any] = Field(None, alias="1")
    language: Optional[Any] = Field(None, alias="2")
    source: Optional[int] = Field(None, alias="3")

__all__ = (
    "EditCustomServices",
    "GetAdvertisementBot",
    "GetBotBanners",
    "GetBotsByCategory",
    "GetCategorizedBots",
    "GetCustomServices",
    "GetRecommendedBots",
    "GetRecommendedServices",
    "GetServices",
    "GetTrendBots",
    "GetUserRepeatedBots",
    "SearchServices",
)
