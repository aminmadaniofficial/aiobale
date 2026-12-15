from typing import Optional
from pydantic import Field

from ...enums import Services
from ...types.responses import DefaultResponse
from ..base import BaleMethod


class ReactToStory(BaleMethod[DefaultResponse]):
    """
    Leaves an emoji reaction or like on a story.
    """
    __service__ = Services.STORY.value
    __method__ = "ReactToStory"
    __returning__ = DefaultResponse

    story_id: str = Field(..., alias="1")
    reaction: str = Field("❤", alias="2")
    type: int = Field(1, alias="3")
    reaction_type: int = Field(0, alias="4")
    reaction_text: Optional[str] = Field(None, alias="5")
