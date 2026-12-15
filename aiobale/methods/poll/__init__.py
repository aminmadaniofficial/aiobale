from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class ClosePoll(BaleMethod):
    """RPC method `ClosePoll` on service `Services.POLL`."""

    __service__ = Services.POLL.value
    __method__ = "ClosePoll"
    __returning__ = BaleObject

    poll_id: Optional[int] = Field(None, alias="1")

class CreatePoll(BaleMethod):
    """RPC method `CreatePoll` on service `Services.POLL`."""

    __service__ = Services.POLL.value
    __method__ = "CreatePoll"
    __returning__ = BaleObject

    poll_message: Optional[Any] = Field(None, alias="1")
    create_at: Optional[int] = Field(None, alias="2")
    expeer: Optional[Any] = Field(None, alias="3")

class GetFullPollResult(BaleMethod):
    """RPC method `GetFullPollResult` on service `Services.POLL`."""

    __service__ = Services.POLL.value
    __method__ = "GetFullPollResult"
    __returning__ = BaleObject

    poll_id: Optional[int] = Field(None, alias="1")

class GetPollResults(BaleMethod):
    """RPC method `GetPollResults` on service `Services.POLL`."""

    __service__ = Services.POLL.value
    __method__ = "GetPollResults"
    __returning__ = BaleObject

    poll_ids: Optional[List[int]] = Field(None, alias="1")

class Vote(BaleMethod):
    """RPC method `Vote` on service `Services.POLL`."""

    __service__ = Services.POLL.value
    __method__ = "Vote"
    __returning__ = BaleObject

    poll_id: Optional[int] = Field(None, alias="1")
    is_retract: Optional[bool] = Field(None, alias="2")
    vote_at: Optional[int] = Field(None, alias="3")
    option_ids: Optional[List[int]] = Field(None, alias="4")

__all__ = (
    "ClosePoll",
    "CreatePoll",
    "GetFullPollResult",
    "GetPollResults",
    "Vote",
)
