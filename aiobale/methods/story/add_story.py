from typing import Optional, List
from pydantic import Field

from ...enums import Services
from ...types import MediaStory, TextStory
from ...types.responses import StoryIdResponse
from ..base import BaleMethod


class AddStory(BaleMethod[StoryIdResponse]):
    """
    Publishes a new story for the current user.
    """
    __service__ = Services.STORY.value
    __method__ = "AddStory"
    __returning__ = StoryIdResponse

    media_story: Optional[MediaStory] = Field(None, alias="1")
    text_story: Optional[TextStory] = Field(None, alias="2")
    tag_ids: List[int] = Field(default_factory=list, alias="10")
    expiration_type: int = Field(0, alias="11")
    exception_type: int = Field(0, alias="12")
