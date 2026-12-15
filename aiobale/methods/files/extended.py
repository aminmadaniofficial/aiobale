from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class FileUploadCancel(BaleMethod):
    """RPC method `FileUploadCancel` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "FileUploadCancel"
    __returning__ = BaleObject

    file: Optional[Any] = Field(None, alias="1")

class GetFileHashes(BaleMethod):
    """RPC method `GetFileHashes` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "GetFileHashes"
    __returning__ = BaleObject

    file: Optional[Any] = Field(None, alias="1")
    offset: Optional[int] = Field(None, alias="2")

class GetNasimFilePublicUrl(BaleMethod):
    """RPC method `GetNasimFilePublicUrl` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "GetNasimFilePublicUrl"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    file: Optional[Any] = Field(None, alias="2")
    filename: Optional[Any] = Field(None, alias="3")

class GetNasimFileUploadResume(BaleMethod):
    """RPC method `GetNasimFileUploadResume` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "GetNasimFileUploadResume"
    __returning__ = BaleObject

    file: Optional[Any] = Field(None, alias="1")

class GetNasimFileUrls(BaleMethod):
    """RPC method `GetNasimFileUrls` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "GetNasimFileUrls"
    __returning__ = BaleObject

    files: Optional[List[Any]] = Field(None, alias="1")
    ciphertext: Optional[bool] = Field(None, alias="2")

class GetUploadLimits(BaleMethod):
    """RPC method `GetUploadLimits` on service `Services.FILES`."""

    __service__ = Services.FILES.value
    __method__ = "GetUploadLimits"
    __returning__ = BaleObject

__all__ = (
    "FileUploadCancel",
    "GetFileHashes",
    "GetNasimFilePublicUrl",
    "GetNasimFileUploadResume",
    "GetNasimFileUrls",
    "GetUploadLimits",
)
