from pydantic import Field

from ...enums import Services
from ...types.responses import StoryViewersResponse
from ..base import BaleMethod


class GetViewers(BaleMethod[StoryViewersResponse]):
    """
    Fetches the viewers and statistics of a story.
    """
    __service__ = Services.STORY.value
    __method__ = "GetViewers"
    __returning__ = StoryViewersResponse

    story_id: str = Field(..., alias="1")
