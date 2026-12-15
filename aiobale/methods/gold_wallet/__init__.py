from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetBalance(BaleMethod):
    """RPC method `GetBalance` on service `Services.BALEBANK_GOLD_WALLET`."""

    __service__ = Services.BALEBANK_GOLD_WALLET.value
    __method__ = "GetBalance"
    __returning__ = BaleObject

class GetFixIncomeBalance(BaleMethod):
    """RPC method `GetFixIncomeBalance` on service `Services.BALEBANK_GOLD_WALLET`."""

    __service__ = Services.BALEBANK_GOLD_WALLET.value
    __method__ = "GetFixIncomeBalance"
    __returning__ = BaleObject

__all__ = (
    "GetBalance",
    "GetFixIncomeBalance",
)
