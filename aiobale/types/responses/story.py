from __future__ import annotations

from typing import List, Optional, Any, Union
from pydantic import Field

from ..base import BaleObject
from ..story import StoryItem, ChannelStoryItem, StoryViewer


class StoryIdResponse(BaleObject):
    """
    Response returned when a story is created.
    """
    story_id: str = Field(..., alias="1")
    """The unique string ID of the created story."""


class StoriesResponse(BaleObject):
    """
    Response containing stories from contacts.
    """
    stories: List[StoryItem] = Field(default_factory=list, alias="1")


class AllStoriesResponse(BaleObject):
    """
    Response returned by GetAllStories.
    """
    user_stories: List[StoryItem] = Field(default_factory=list, alias="1")
    channel_stories: List[ChannelStoryItem] = Field(default_factory=list, alias="2")
    bot_stories: List[Any] = Field(default_factory=list, alias="3")
    popularity_list: Optional[Union[List[Any], dict]] = Field(default_factory=list, alias="4")
    most_popular_stories: List[ChannelStoryItem] = Field(default_factory=list, alias="5")


class StoryDetailsResponse(BaleObject):
    """
    Response returned by GetStoryById.
    """
    story: Optional[StoryItem] = Field(None, alias="1")
    channel_story: Optional[ChannelStoryItem] = Field(None, alias="2")


class StoryViewersResponse(BaleObject):
    """
    Response returned by GetViewers.
    """
    viewers: List[StoryViewer] = Field(default_factory=list, alias="1")
    view_count: int = Field(0, alias="2")
    like_count: int = Field(0, alias="3")
    link_click_count: int = Field(0, alias="4")
    emoji_count: int = Field(0, alias="5")
    restory_count: int = Field(0, alias="6")
