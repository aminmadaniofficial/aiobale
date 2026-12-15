from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AskBotReviewCallback(BaleMethod):
    """RPC method `AskBotReviewCallback` on service `Services.TIMCHE`."""

    __service__ = Services.TIMCHE.value
    __method__ = "AskBotReviewCallback"
    __returning__ = BaleObject

    bot_id: Optional[int] = Field(None, alias="1")
    payload: Optional[str] = Field(None, alias="2")

class GetBotPage(BaleMethod):
    """RPC method `GetBotPage` on service `Services.TIMCHE`."""

    __service__ = Services.TIMCHE.value
    __method__ = "GetBotPage"
    __returning__ = BaleObject

    bot_id: Optional[int] = Field(None, alias="1")

class GetHomePage(BaleMethod):
    """RPC method `GetHomePage` on service `Services.TIMCHE`."""

    __service__ = Services.TIMCHE.value
    __method__ = "GetHomePage"
    __returning__ = BaleObject

class GetSectionPage(BaleMethod):
    """RPC method `GetSectionPage` on service `Services.TIMCHE`."""

    __service__ = Services.TIMCHE.value
    __method__ = "GetSectionPage"
    __returning__ = BaleObject

    section_id: Optional[int] = Field(None, alias="1")

class SubmitReview(BaleMethod):
    """RPC method `SubmitReview` on service `Services.TIMCHE`."""

    __service__ = Services.TIMCHE.value
    __method__ = "SubmitReview"
    __returning__ = BaleObject

    bot_id: Optional[int] = Field(None, alias="1")
    rating: Optional[Any] = Field(None, alias="2")
    comment: Optional[Any] = Field(None, alias="3")
    payload: Optional[Any] = Field(None, alias="4")
    origin: Optional[int] = Field(None, alias="5")
    language: Optional[Any] = Field(None, alias="6")

__all__ = (
    "AskBotReviewCallback",
    "GetBotPage",
    "GetHomePage",
    "GetSectionPage",
    "SubmitReview",
)
