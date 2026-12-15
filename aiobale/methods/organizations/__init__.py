from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetUserOrganizationInfo(BaleMethod):
    """RPC method `GetUserOrganizationInfo` on service `Services.ORGANIZATIONS`."""

    __service__ = Services.ORGANIZATIONS.value
    __method__ = "GetUserOrganizationInfo"
    __returning__ = BaleObject

class GetUserOrganizationalContacts(BaleMethod):
    """RPC method `GetUserOrganizationalContacts` on service `Services.ORGANIZATIONS`."""

    __service__ = Services.ORGANIZATIONS.value
    __method__ = "GetUserOrganizationalContacts"
    __returning__ = BaleObject

__all__ = (
    "GetUserOrganizationInfo",
    "GetUserOrganizationalContacts",
)
