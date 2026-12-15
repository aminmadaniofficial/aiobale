from typing import Optional, List
from pydantic import Field

from ...enums import Services
from ...types import Peer, MediaStory, TextStory
from ...types.responses import StoryIdResponse
from ..base import BaleMethod


class AddChannelStory(BaleMethod[StoryIdResponse]):
    """
    Publishes a new story for a channel.
    """
    __service__ = Services.STORY.value
    __method__ = "AddChannelStory"
    __returning__ = StoryIdResponse

    peer: Peer = Field(..., alias="1")
    media_story: Optional[MediaStory] = Field(None, alias="2")
    text_story: Optional[TextStory] = Field(None, alias="6")
    has_reply: bool = Field(False, alias="3")
    tag_ids: List[int] = Field(default_factory=list, alias="4")
    expiration_type: int = Field(0, alias="5")
