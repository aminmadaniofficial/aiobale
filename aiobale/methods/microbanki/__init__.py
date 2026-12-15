from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetBamServiceToken(BaleMethod):
    """RPC method `GetBamServiceToken` on service `Services.MICROBANKI`."""

    __service__ = Services.MICROBANKI.value
    __method__ = "GetBamServiceToken"
    __returning__ = BaleObject

    service: Optional[int] = Field(None, alias="1")

class GetMoneyRequestDetails(BaleMethod):
    """RPC method `GetMoneyRequestDetails` on service `Services.MICROBANKI`."""

    __service__ = Services.MICROBANKI.value
    __method__ = "GetMoneyRequestDetails"
    __returning__ = BaleObject

    message: Optional[Any] = Field(None, alias="1")

class GetMoneyRequestPaymentList(BaleMethod):
    """RPC method `GetMoneyRequestPaymentList` on service `Services.MICROBANKI`."""

    __service__ = Services.MICROBANKI.value
    __method__ = "GetMoneyRequestPaymentList"
    __returning__ = BaleObject

    message: Optional[Any] = Field(None, alias="1")
    load_more_state: Optional[Any] = Field(None, alias="2")

__all__ = (
    "GetBamServiceToken",
    "GetMoneyRequestDetails",
    "GetMoneyRequestPaymentList",
)
