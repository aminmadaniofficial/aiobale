"""
NOTE: Live smoke-tested on next-ws.bale.ai (2026-12-21):
`bale.sarrafi.v1.Sarrafi` returned `grpc_status=14 (UNAVAILABLE: no healthy upstream)`.
Kept for backwards compatibility; upstream service unavailable during testing.
"""

from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AuthenticateUser(BaleMethod):
    """RPC method `AuthenticateUser` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "AuthenticateUser"
    __returning__ = BaleObject

    national_code: Optional[str] = Field(None, alias="1")
    account_number: Optional[str] = Field(None, alias="2")

class CreateOrder(BaleMethod):
    """RPC method `CreateOrder` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "CreateOrder"
    __returning__ = BaleObject

    symbol: Optional[int] = Field(None, alias="1")
    side: Optional[int] = Field(None, alias="2")
    price: Optional[str] = Field(None, alias="3")
    quantity: Optional[str] = Field(None, alias="4")

class GetChargeToken(BaleMethod):
    """RPC method `GetChargeToken` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetChargeToken"
    __returning__ = BaleObject

    currency: Optional[int] = Field(None, alias="1")
    amount: Optional[str] = Field(None, alias="2")

class GetDepth(BaleMethod):
    """RPC method `GetDepth` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetDepth"
    __returning__ = BaleObject

    symbol: Optional[int] = Field(None, alias="1")
    limit: Optional[int] = Field(None, alias="2")

class GetOrder(BaleMethod):
    """RPC method `GetOrder` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetOrder"
    __returning__ = BaleObject

    order_id: Optional[str] = Field(None, alias="1")

class GetOrders(BaleMethod):
    """RPC method `GetOrders` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetOrders"
    __returning__ = BaleObject

class GetSession(BaleMethod):
    """RPC method `GetSession` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetSession"
    __returning__ = BaleObject

    symbol: Optional[int] = Field(None, alias="1")

class GetTickers(BaleMethod):
    """RPC method `GetTickers` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetTickers"
    __returning__ = BaleObject

class GetWallet(BaleMethod):
    """RPC method `GetWallet` on service `Services.SARRAFI`."""

    __service__ = Services.SARRAFI.value
    __method__ = "GetWallet"
    __returning__ = BaleObject

__all__ = (
    "AuthenticateUser",
    "CreateOrder",
    "GetChargeToken",
    "GetDepth",
    "GetOrder",
    "GetOrders",
    "GetSession",
    "GetTickers",
    "GetWallet",
)
