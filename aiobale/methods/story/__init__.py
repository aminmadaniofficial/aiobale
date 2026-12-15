from .add_story import AddStory
from .add_channel_story import AddChannelStory
from .get_stories import GetStories
from .get_all_stories import GetAllStories
from .get_story_by_id import GetStoryById
from .react_to_story import ReactToStory
from .remove_story import RemoveStory
from .get_viewers import GetViewers

__all__ = (
    "AddStory",
    "AddChannelStory",
    "GetStories",
    "GetAllStories",
    "GetStoryById",
    "ReactToStory",
    "RemoveStory",
    "GetViewers",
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

# --- Extended auto-extracted methods ---
from .extended import (
    AddBotStory,
    CanAddBotStory,
    CheckLinkValidity,
    GetBotStories,
    GetChannelStories,
    GetDefaultStoryBackgrounds,
    GetMostPopularStories,
    GetStoriesByList,
    GetStoryReactionEmojis,
    GetStoryTags,
    GetStoryWidgets,
    GetUserPrivacyConfig,
    GetUserStoryConfig,
    GetViewersCount,
    SetUserPrivacyConfig,
    SetUserStoryConfig,
)
