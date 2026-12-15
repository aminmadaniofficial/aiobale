from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddBotStory(BaleMethod):
    """RPC method `AddBotStory` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "AddBotStory"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    media_story: Optional[Any] = Field(None, alias="2")
    text_story: Optional[Any] = Field(None, alias="3")
    tag_ids: Optional[List[int]] = Field(None, alias="4")
    expiration_type: Optional[int] = Field(None, alias="5")

class CanAddBotStory(BaleMethod):
    """RPC method `CanAddBotStory` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "CanAddBotStory"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")

class CheckLinkValidity(BaleMethod):
    """RPC method `CheckLinkValidity` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "CheckLinkValidity"
    __returning__ = BaleObject

    ex_peer: Optional[Any] = Field(None, alias="1")
    link: Optional[str] = Field(None, alias="2")

class GetBotStories(BaleMethod):
    """RPC method `GetBotStories` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetBotStories"
    __returning__ = BaleObject

class GetChannelStories(BaleMethod):
    """RPC method `GetChannelStories` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetChannelStories"
    __returning__ = BaleObject

class GetDefaultStoryBackgrounds(BaleMethod):
    """RPC method `GetDefaultStoryBackgrounds` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetDefaultStoryBackgrounds"
    __returning__ = BaleObject

class GetMostPopularStories(BaleMethod):
    """RPC method `GetMostPopularStories` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetMostPopularStories"
    __returning__ = BaleObject

    get_special_stories: Optional[Any] = Field(None, alias="1")
    optimization: Optional[int] = Field(None, alias="2")

class GetStoriesByList(BaleMethod):
    """RPC method `GetStoriesByList` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetStoriesByList"
    __returning__ = BaleObject

    ex_peers: Optional[List[Any]] = Field(None, alias="1")

class GetStoryReactionEmojis(BaleMethod):
    """RPC method `GetStoryReactionEmojis` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetStoryReactionEmojis"
    __returning__ = BaleObject

class GetStoryTags(BaleMethod):
    """RPC method `GetStoryTags` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetStoryTags"
    __returning__ = BaleObject

class GetStoryWidgets(BaleMethod):
    """RPC method `GetStoryWidgets` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetStoryWidgets"
    __returning__ = BaleObject

    story_id: Optional[str] = Field(None, alias="1")

class GetUserPrivacyConfig(BaleMethod):
    """RPC method `GetUserPrivacyConfig` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetUserPrivacyConfig"
    __returning__ = BaleObject

class GetUserStoryConfig(BaleMethod):
    """RPC method `GetUserStoryConfig` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetUserStoryConfig"
    __returning__ = BaleObject

    key: Optional[List[int]] = Field(None, alias="1")
    ex_peer: Optional[Any] = Field(None, alias="2")

class GetViewersCount(BaleMethod):
    """RPC method `GetViewersCount` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "GetViewersCount"
    __returning__ = BaleObject

    story_id: Optional[str] = Field(None, alias="1")

class SetUserPrivacyConfig(BaleMethod):
    """RPC method `SetUserPrivacyConfig` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "SetUserPrivacyConfig"
    __returning__ = BaleObject

    config: Optional[Any] = Field(None, alias="1")

class SetUserStoryConfig(BaleMethod):
    """RPC method `SetUserStoryConfig` on service `Services.STORY`."""

    __service__ = Services.STORY.value
    __method__ = "SetUserStoryConfig"
    __returning__ = BaleObject

    set_type: Optional[int] = Field(None, alias="1")
    config: Optional[Any] = Field(None, alias="2")
    ex_peer: Optional[Any] = Field(None, alias="3")

__all__ = (
    "AddBotStory",
    "CanAddBotStory",
    "CheckLinkValidity",
    "GetBotStories",
    "GetChannelStories",
    "GetDefaultStoryBackgrounds",
    "GetMostPopularStories",
    "GetStoriesByList",
    "GetStoryReactionEmojis",
    "GetStoryTags",
    "GetStoryWidgets",
    "GetUserPrivacyConfig",
    "GetUserStoryConfig",
    "GetViewersCount",
    "SetUserPrivacyConfig",
    "SetUserStoryConfig",
)
