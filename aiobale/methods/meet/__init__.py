from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AcceptCall(BaleMethod):
    """RPC method `AcceptCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "AcceptCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    invite_enable: Optional[Any] = Field(None, alias="2")

class AnswerCallJoinRequest(BaleMethod):
    """RPC method `AnswerCallJoinRequest` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "AnswerCallJoinRequest"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    requester_identifier: Optional[str] = Field(None, alias="2")
    is_allowed: Optional[bool] = Field(None, alias="3")

class AskToJoinCall(BaleMethod):
    """RPC method `AskToJoinCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "AskToJoinCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    name: Optional[str] = Field(None, alias="2")

class DeleteCallLogs(BaleMethod):
    """RPC method `DeleteCallLogs` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "DeleteCallLogs"
    __returning__ = BaleObject

    call_ids: Optional[List[Any]] = Field(None, alias="1")
    all: Optional[bool] = Field(None, alias="2")
    invert: Optional[bool] = Field(None, alias="3")

class DeleteStream(BaleMethod):
    """RPC method `DeleteStream` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "DeleteStream"
    __returning__ = BaleObject

    stream_user: Optional[Any] = Field(None, alias="1")

class DiscardCall(BaleMethod):
    """RPC method `DiscardCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "DiscardCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    duration: Optional[int] = Field(None, alias="2")
    reason: Optional[int] = Field(None, alias="3")
    type: Optional[int] = Field(None, alias="4")

class FinishRtcStatsUpload(BaleMethod):
    """RPC method `FinishRtcStatsUpload` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "FinishRtcStatsUpload"
    __returning__ = BaleObject

    upload_key: Optional[str] = Field(None, alias="1")

class GenerateCallLink(BaleMethod):
    """RPC method `GenerateCallLink` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GenerateCallLink"
    __returning__ = BaleObject

    is_public: Optional[bool] = Field(None, alias="1")
    call_id: Optional[Any] = Field(None, alias="2")
    title: Optional[Any] = Field(None, alias="3")

class GetCallLinkDetails(BaleMethod):
    """RPC method `GetCallLinkDetails` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetCallLinkDetails"
    __returning__ = BaleObject

    session: Optional[str] = Field(None, alias="1")

class GetCallLogs(BaleMethod):
    """RPC method `GetCallLogs` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetCallLogs"
    __returning__ = BaleObject

    page_number: Optional[Any] = Field(None, alias="1")
    page_size: Optional[Any] = Field(None, alias="2")
    after_date: Optional[Any] = Field(None, alias="3")
    before_date: Optional[Any] = Field(None, alias="4")

class GetCallState(BaleMethod):
    """RPC method `GetCallState` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetCallState"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")

class GetGroupCall(BaleMethod):
    """RPC method `GetGroupCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetGroupCall"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetOngoingCalls(BaleMethod):
    """RPC method `GetOngoingCalls` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetOngoingCalls"
    __returning__ = BaleObject

    page_number: Optional[Any] = Field(None, alias="1")
    page_size: Optional[Any] = Field(None, alias="2")

class GetWssURL(BaleMethod):
    """RPC method `GetWssURL` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "GetWssURL"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")

class InviteToCall(BaleMethod):
    """RPC method `InviteToCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "InviteToCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    invitees: Optional[List[Any]] = Field(None, alias="2")

class JoinGroupCall(BaleMethod):
    """RPC method `JoinGroupCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "JoinGroupCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    name: Optional[Any] = Field(None, alias="2")

class LeaveGroupCall(BaleMethod):
    """RPC method `LeaveGroupCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "LeaveGroupCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    end: Optional[bool] = Field(None, alias="2")

class MuteParticipant(BaleMethod):
    """RPC method `MuteParticipant` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "MuteParticipant"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    identity: Optional[str] = Field(None, alias="2")
    track_id: Optional[str] = Field(None, alias="3")
    revoke_publish_permission: Optional[bool] = Field(None, alias="4")

class ReceiveCall(BaleMethod):
    """RPC method `ReceiveCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "ReceiveCall"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")

class RemoveParticipant(BaleMethod):
    """RPC method `RemoveParticipant` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "RemoveParticipant"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    identity: Optional[str] = Field(None, alias="2")
    block_from_call: Optional[bool] = Field(None, alias="3")

class SendCallReaction(BaleMethod):
    """RPC method `SendCallReaction` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "SendCallReaction"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    reaction: Optional[str] = Field(None, alias="2")

class SendFanoosEvent(BaleMethod):
    """RPC method `SendFanoosEvent` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "SendFanoosEvent"
    __returning__ = BaleObject

class SetLinkTitle(BaleMethod):
    """RPC method `SetLinkTitle` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "SetLinkTitle"
    __returning__ = BaleObject

    title: Optional[str] = Field(None, alias="1")
    call_id: Optional[Any] = Field(None, alias="2")
    link_url: Optional[Any] = Field(None, alias="3")

class StartCall(BaleMethod):
    """RPC method `StartCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StartCall"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="2")
    video: Optional[bool] = Field(None, alias="3")
    internal_call: Optional[Any] = Field(None, alias="4")
    sip_call: Optional[Any] = Field(None, alias="5")
    live_kit_call: Optional[Any] = Field(None, alias="6")

class StartGroupCall(BaleMethod):
    """RPC method `StartGroupCall` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StartGroupCall"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")
    random_id: Optional[int] = Field(None, alias="2")
    video: Optional[bool] = Field(None, alias="3")
    mode: Optional[int] = Field(None, alias="4")
    invitees: Optional[List[Any]] = Field(None, alias="5")

class StartRecording(BaleMethod):
    """RPC method `StartRecording` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StartRecording"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    layout: Optional[str] = Field(None, alias="2")
    quality: Optional[int] = Field(None, alias="3")

class StartRtcStatsUpload(BaleMethod):
    """RPC method `StartRtcStatsUpload` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StartRtcStatsUpload"
    __returning__ = BaleObject

    session: Optional[Any] = Field(None, alias="1")

class StartStream(BaleMethod):
    """RPC method `StartStream` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StartStream"
    __returning__ = BaleObject

    stream_user: Optional[Any] = Field(None, alias="1")
    url: Optional[str] = Field(None, alias="2")
    rtmp_server: Optional[str] = Field(None, alias="3")

class StopRecording(BaleMethod):
    """RPC method `StopRecording` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "StopRecording"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")

class SubmitCallFeedback(BaleMethod):
    """RPC method `SubmitCallFeedback` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "SubmitCallFeedback"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    rate: Optional[int] = Field(None, alias="2")
    user_opinion: Optional[Any] = Field(None, alias="3")
    client_: Optional[int] = Field(None, alias="4")
    client_version: Optional[Any] = Field(None, alias="5")
    is_stream: Optional[Any] = Field(None, alias="7")

class TakeCallAction(BaleMethod):
    """RPC method `TakeCallAction` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "TakeCallAction"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    lower_hand: Optional[Any] = Field(None, alias="2")
    raise_hand: Optional[Any] = Field(None, alias="3")

class UpdateLayout(BaleMethod):
    """RPC method `UpdateLayout` on service `Services.MEET`."""

    __service__ = Services.MEET.value
    __method__ = "UpdateLayout"
    __returning__ = BaleObject

    call_id: Optional[int] = Field(None, alias="1")
    requested_layout: Optional[str] = Field(None, alias="2")

__all__ = (
    "AcceptCall",
    "AnswerCallJoinRequest",
    "AskToJoinCall",
    "DeleteCallLogs",
    "DeleteStream",
    "DiscardCall",
    "FinishRtcStatsUpload",
    "GenerateCallLink",
    "GetCallLinkDetails",
    "GetCallLogs",
    "GetCallState",
    "GetGroupCall",
    "GetOngoingCalls",
    "GetWssURL",
    "InviteToCall",
    "JoinGroupCall",
    "LeaveGroupCall",
    "MuteParticipant",
    "ReceiveCall",
    "RemoveParticipant",
    "SendCallReaction",
    "SendFanoosEvent",
    "SetLinkTitle",
    "StartCall",
    "StartGroupCall",
    "StartRecording",
    "StartRtcStatsUpload",
    "StartStream",
    "StopRecording",
    "SubmitCallFeedback",
    "TakeCallAction",
    "UpdateLayout",
)
