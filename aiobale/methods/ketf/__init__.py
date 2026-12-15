from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class GetBotGroupPermissions(BaleMethod):
    """RPC method `GetBotGroupPermissions` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetBotGroupPermissions"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")
    group_id: Optional[int] = Field(None, alias="2")

class GetBotInfo(BaleMethod):
    """RPC method `GetBotInfo` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetBotInfo"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")

class GetBotWhiteList(BaleMethod):
    """RPC method `GetBotWhiteList` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetBotWhiteList"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")

class GetBots(BaleMethod):
    """RPC method `GetBots` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetBots"
    __returning__ = BaleObject

    pagination: Optional[Any] = Field(None, alias="1")

class GetInlineBotResults(BaleMethod):
    """RPC method `GetInlineBotResults` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetInlineBotResults"
    __returning__ = BaleObject

    query: Optional[str] = Field(None, alias="1")
    peer: Optional[Any] = Field(None, alias="2")
    bot_user_id: Optional[int] = Field(None, alias="3")
    offset: Optional[str] = Field(None, alias="4")

class GetPaymentDetails(BaleMethod):
    """RPC method `GetPaymentDetails` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetPaymentDetails"
    __returning__ = BaleObject

    purchase_message_id: Optional[Any] = Field(None, alias="1")
    invoice_identifier: Optional[Any] = Field(None, alias="2")

class GetUserContext(BaleMethod):
    """RPC method `GetUserContext` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "GetUserContext"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")

class InvokeCustomAction(BaleMethod):
    """RPC method `InvokeCustomAction` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "InvokeCustomAction"
    __returning__ = BaleObject

    id: Optional[str] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")
    peer: Optional[Any] = Field(None, alias="3")
    open_dialog_action: Optional[Any] = Field(None, alias="4")
    done: Optional[Any] = Field(None, alias="5")

class MakePayment(BaleMethod):
    """RPC method `MakePayment` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "MakePayment"
    __returning__ = BaleObject

    payment_session_id: Optional[str] = Field(None, alias="1")
    payment_option_id: Optional[str] = Field(None, alias="2")
    wallet: Optional[Any] = Field(None, alias="3")
    gateway: Optional[Any] = Field(None, alias="4")

class SendAuthenticatedInlineCallBackData(BaleMethod):
    """RPC method `SendAuthenticatedInlineCallBackData` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "SendAuthenticatedInlineCallBackData"
    __returning__ = BaleObject

    template_message_id: Optional[Any] = Field(None, alias="1")
    data: Optional[Any] = Field(None, alias="2")

class SendInlineCallBackData(BaleMethod):
    """RPC method `SendInlineCallBackData` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "SendInlineCallBackData"
    __returning__ = BaleObject

    history_message_identifier: Optional[Any] = Field(None, alias="1")
    data: Optional[Any] = Field(None, alias="2")

class SendInlineCallback(BaleMethod):
    """RPC method `SendInlineCallback` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "SendInlineCallback"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    message_id: Optional[Any] = Field(None, alias="2")
    data: Optional[Any] = Field(None, alias="3")

class SendMiniAppData(BaleMethod):
    """RPC method `SendMiniAppData` on service `Services.KETF`."""

    __service__ = Services.KETF.value
    __method__ = "SendMiniAppData"
    __returning__ = BaleObject

    bot_user_id: Optional[int] = Field(None, alias="1")
    query_id: Optional[Any] = Field(None, alias="2")
    data: Optional[Any] = Field(None, alias="3")
    button_text: Optional[Any] = Field(None, alias="4")

__all__ = (
    "GetBotGroupPermissions",
    "GetBotInfo",
    "GetBotWhiteList",
    "GetBots",
    "GetInlineBotResults",
    "GetPaymentDetails",
    "GetUserContext",
    "InvokeCustomAction",
    "MakePayment",
    "SendAuthenticatedInlineCallBackData",
    "SendInlineCallBackData",
    "SendInlineCallback",
    "SendMiniAppData",
)
