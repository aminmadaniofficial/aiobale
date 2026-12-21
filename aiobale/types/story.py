from __future__ import annotations

from enum import Enum
from typing import Optional, List, Any, Union
from pydantic import Field, field_validator

from .base import BaleObject
from .peer import Peer
from .values import IntValue


class StoryType(int, Enum):
    """
    Enum representing different types of stories on Bale.
    """
    USER = 0
    CHANNEL = 1
    PENDING_SEND = 2
    CHANNEL_STORY_UPLOADED_BY_USER = 4
    BOT = 5


class TextStoryConfig(BaleObject):
    """
    Configuration and styling for a text story.
    """
    text_font: str = Field("Default", alias="1")
    """Font name (e.g., Shabnam, Vazir, Default)."""

    background_color: str = Field("#09b188", alias="2")
    """Background hex or gradient string."""

    text_color: str = Field("#ffffff", alias="3")
    """Text hex color string."""


class TextStory(BaleObject):
    """
    Represents text content for a story.
    """
    text: str = Field(..., alias="1")
    """The text message of the story."""

    config: Optional[TextStoryConfig] = Field(None, alias="2")
    """Visual styling configuration for the text story."""


class MediaStory(BaleObject):
    """
    Represents media content (photo or video) for a story.
    """
    file_location: Optional[dict] = Field(None, alias="1")
    """File location identifier on Bale CDN."""

    fast_thumb: Optional[Union[bytes, dict]] = Field(None, alias="2")
    """Fast preview thumbnail binary data or FastThumb object."""

    file_size: Union[int, str] = Field(0, alias="3")
    """File size in bytes."""

    video: Optional[dict] = Field(None, alias="4")
    """Video metadata if this is a video story."""

    widget: List[dict] = Field(default_factory=list, alias="5")
    """Interactive widgets attached to the story (links, stickers, etc.)."""


class StoryContent(BaleObject):
    """
    Wrapper for story media or text content.
    """
    media: Optional[MediaStory] = Field(None, alias="1")
    """Media story content if present."""

    text: Optional[TextStory] = Field(None, alias="2")
    """Text story content if present."""


class QuotedStory(BaleObject):
    """
    Represents a story referenced in a reply.
    """
    story_id: str = Field(..., alias="1")
    """ID of the referenced story."""

    owner: Optional[Peer] = Field(None, alias="2")
    """Peer of the story creator/owner."""


class StoryReaction(BaleObject):
    """
    Reaction summary on a story.
    """
    reaction: str = Field(..., alias="1")
    """Emoji reaction string (e.g., '❤')."""

    count: int = Field(0, alias="2")
    """Reaction count."""


class StoryItem(BaleObject):
    """
    Represents a story on Bale.
    """
    id: str = Field(..., alias="1")
    """Unique ID of the story."""

    owner_user_id: int = Field(0, alias="2")
    """User ID of the story owner."""

    reaction: Optional[str] = Field(None, alias="3")
    """My current reaction to this story."""

    @field_validator("reaction", mode="before")
    @classmethod
    def _unwrap_reaction(cls, v: Any) -> Optional[str]:
        if isinstance(v, dict):
            val = v.get("1")
            return str(val) if val is not None else None
        return v

    created_at: int = Field(0, alias="4")
    """Timestamp in milliseconds when the story was created."""

    story_content: Optional[StoryContent] = Field(None, alias="5")
    """Story content (media or text)."""

    has_widget: bool = Field(False, alias="6")
    """Whether the story has interactive widgets."""

    has_reply: bool = Field(False, alias="7")
    """Whether replying is enabled for this story."""

    is_hidden: bool = Field(False, alias="8")
    """Whether the story is hidden."""

    is_mutual: bool = Field(False, alias="9")
    """Whether the story is from a mutual contact."""

    tag_ids: Union[List[int], str, bytes] = Field(default_factory=list, alias="10")
    """Tags attached to the story."""

    story_content_type: int = Field(0, alias="11")
    """Content type identifier."""

    reactions: List[StoryReaction] = Field(default_factory=list, alias="12")
    """List of reactions on this story."""

    @field_validator("reactions", mode="before")
    @classmethod
    def _normalize_reactions(cls, v: Any) -> list:
        if isinstance(v, list):
            return v
        if isinstance(v, dict) and isinstance(v.get("1"), str):
            return [v]
        return []


class ChannelStoryItem(BaleObject):
    """
    Represents a story published in a channel.
    """
    id: str = Field(..., alias="1")
    owner_user_id: int = Field(0, alias="2")
    reaction: Optional[str] = Field(None, alias="3")
    created_at: int = Field(0, alias="4")
    story_content: Optional[MediaStory] = Field(None, alias="5")
    has_reply: bool = Field(False, alias="6")
    peer: Optional[Union[Peer, dict]] = Field(None, alias="7")
    has_widget: bool = Field(False, alias="8")
    tag_ids: Union[List[int], str, bytes] = Field(default_factory=list, alias="9")
    story_content_type: int = Field(0, alias="10")
    reactions: List[StoryReaction] = Field(default_factory=list, alias="11")
    is_hidden: bool = Field(False, alias="12")

    @field_validator("reaction", mode="before")
    @classmethod
    def _unwrap_channel_reaction(cls, v: Any) -> Optional[str]:
        if isinstance(v, dict):
            val = v.get("1")
            return str(val) if val is not None else None
        return v

    @field_validator("reactions", mode="before")
    @classmethod
    def _normalize_channel_reactions(cls, v: Any) -> list:
        if isinstance(v, list):
            return v
        if isinstance(v, dict) and isinstance(v.get("1"), str):
            return [v]
        return []


class StoryViewer(BaleObject):
    """
    Represents a user who viewed a story.
    """
    reaction: Optional[str] = Field(None, alias="1")
    """Reaction left by the viewer if any."""

    user_id: int = Field(..., alias="2")
    """User ID of the viewer."""

    reacted_at: int = Field(0, alias="3")
    """View / reaction timestamp in milliseconds."""

    reaction_data: List[dict] = Field(default_factory=list, alias="4")
    """Additional reaction metadata."""
