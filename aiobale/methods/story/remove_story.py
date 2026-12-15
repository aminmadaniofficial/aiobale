from pydantic import Field

from ...enums import Services
from ...types.responses import DefaultResponse
from ..base import BaleMethod


class RemoveStory(BaleMethod[DefaultResponse]):
    """
    Deletes/removes a story by ID.
    """
    __service__ = Services.STORY.value
    __method__ = "RemoveStory"
    __returning__ = DefaultResponse

    story_id: str = Field(..., alias="1")
