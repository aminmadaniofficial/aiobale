from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetChannelRecommendations(BaleMethod):
    """RPC method `GetChannelRecommendations` on service `Services.RECOMMENDER`."""

    __service__ = Services.RECOMMENDER.value
    __method__ = "GetChannelRecommendations"
    __returning__ = BaleObject

class GetGroupsRecommendation(BaleMethod):
    """RPC method `GetGroupsRecommendation` on service `Services.RECOMMENDER`."""

    __service__ = Services.RECOMMENDER.value
    __method__ = "GetGroupsRecommendation"
    __returning__ = BaleObject

    source: Optional[int] = Field(None, alias="1")

class GetRelatedChannels(BaleMethod):
    """RPC method `GetRelatedChannels` on service `Services.RECOMMENDER`."""

    __service__ = Services.RECOMMENDER.value
    __method__ = "GetRelatedChannels"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")

class GetRelatedGroups(BaleMethod):
    """RPC method `GetRelatedGroups` on service `Services.RECOMMENDER`."""

    __service__ = Services.RECOMMENDER.value
    __method__ = "GetRelatedGroups"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")

__all__ = (
    "GetChannelRecommendations",
    "GetGroupsRecommendation",
    "GetRelatedChannels",
    "GetRelatedGroups",
)
