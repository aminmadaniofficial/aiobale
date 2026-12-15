from typing import Optional
from pydantic import Field

from ...enums import Services
from ...types.responses import StoriesResponse
from ..base import BaleMethod


class GetStories(BaleMethod[StoriesResponse]):
    """
    Fetches stories of user contacts.
    """
    __service__ = Services.STORY.value
    __method__ = "GetStories"
    __returning__ = StoriesResponse

    get_unmutual: Optional[bool] = Field(None, alias="1")
