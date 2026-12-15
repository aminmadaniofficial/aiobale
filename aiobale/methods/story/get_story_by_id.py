from pydantic import Field

from ...enums import Services
from ...types.responses import StoryDetailsResponse
from ..base import BaleMethod


class GetStoryById(BaleMethod[StoryDetailsResponse]):
    """
    Fetches full story details by story ID.
    """
    __service__ = Services.STORY.value
    __method__ = "GetStoryById"
    __returning__ = StoryDetailsResponse

    story_id: str = Field(..., alias="1")
