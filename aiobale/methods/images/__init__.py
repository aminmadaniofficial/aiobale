from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddGif(BaleMethod):
    """RPC method `AddGif` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "AddGif"
    __returning__ = BaleObject

    gif: Optional[Any] = Field(None, alias="1")
    thumb: Optional[bytes] = Field(None, alias="2")
    mime_type: Optional[Any] = Field(None, alias="3")

class AddStickerCollection(BaleMethod):
    """RPC method `AddStickerCollection` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "AddStickerCollection"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")
    access_hash: Optional[int] = Field(None, alias="2")

class AddStickerPack(BaleMethod):
    """RPC method `AddStickerPack` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "AddStickerPack"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")

class GetSavedGifs(BaleMethod):
    """RPC method `GetSavedGifs` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "GetSavedGifs"
    __returning__ = BaleObject

    offset: Optional[Any] = Field(None, alias="1")

class LoadOwnStickers(BaleMethod):
    """RPC method `LoadOwnStickers` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "LoadOwnStickers"
    __returning__ = BaleObject

    offset: Optional[Any] = Field(None, alias="1")

class LoadStickerCollection(BaleMethod):
    """RPC method `LoadStickerCollection` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "LoadStickerCollection"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")
    access_hash: Optional[int] = Field(None, alias="2")

class LoadStickerWebps(BaleMethod):
    """RPC method `LoadStickerWebps` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "LoadStickerWebps"
    __returning__ = BaleObject

    collection_id: Optional[int] = Field(None, alias="1")
    collection_access_hash: Optional[int] = Field(None, alias="2")
    sticker_ids: Optional[List[int]] = Field(None, alias="3")

class RemoveGif(BaleMethod):
    """RPC method `RemoveGif` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "RemoveGif"
    __returning__ = BaleObject

    gif: Optional[Any] = Field(None, alias="1")

class RemoveStickerCollection(BaleMethod):
    """RPC method `RemoveStickerCollection` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "RemoveStickerCollection"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")
    access_hash: Optional[int] = Field(None, alias="2")

class RemoveStickerPack(BaleMethod):
    """RPC method `RemoveStickerPack` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "RemoveStickerPack"
    __returning__ = BaleObject

    id: Optional[int] = Field(None, alias="1")

class UseGif(BaleMethod):
    """RPC method `UseGif` on service `Services.IMAGES`."""

    __service__ = Services.IMAGES.value
    __method__ = "UseGif"
    __returning__ = BaleObject

    gif: Optional[Any] = Field(None, alias="1")
    used_at: Optional[int] = Field(None, alias="2")

__all__ = (
    "AddGif",
    "AddStickerCollection",
    "AddStickerPack",
    "GetSavedGifs",
    "LoadOwnStickers",
    "LoadStickerCollection",
    "LoadStickerWebps",
    "RemoveGif",
    "RemoveStickerCollection",
    "RemoveStickerPack",
    "UseGif",
)
