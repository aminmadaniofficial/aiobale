from pydantic import Field

from ...enums import Services
from ...types.responses import AllStoriesResponse
from ..base import BaleMethod


class GetAllStories(BaleMethod[AllStoriesResponse]):
    """
    Fetches all available stories (users, channels, bots, most popular).
    """
    __service__ = Services.STORY.value
    __method__ = "GetAllStories"
    __returning__ = AllStoriesResponse

    optimization: int = Field(0, alias="1")
