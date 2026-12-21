from __future__ import annotations

from typing import Any, List, Optional
from pydantic import Field

from ...enums import Services
from ...types.base import BaleObject
from ..base import BaleMethod

class AddDiscussionGroupAdmin(BaleMethod):
    """RPC method `AddDiscussionGroupAdmin` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "AddDiscussionGroupAdmin"
    __returning__ = BaleObject

    channel: Optional[Any] = Field(None, alias="1")
    discussion_group: Optional[Any] = Field(None, alias="2")

class CreateGroupWelcomeMessage(BaleMethod):
    """RPC method `CreateGroupWelcomeMessage` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "CreateGroupWelcomeMessage"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="2")
    message: Optional[Any] = Field(None, alias="3")

class DeleteGroupWelcomeMessage(BaleMethod):
    """RPC method `DeleteGroupWelcomeMessage` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "DeleteGroupWelcomeMessage"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="2")

class EditGroupAvatar(BaleMethod):
    """RPC method `EditGroupAvatar` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "EditGroupAvatar"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="4")
    file_location: Optional[Any] = Field(None, alias="3")
    optimizations: Optional[List[int]] = Field(None, alias="5")

class EditGroupDefaultCardNumber(BaleMethod):
    """RPC method `EditGroupDefaultCardNumber` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "EditGroupDefaultCardNumber"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    card_number: Optional[str] = Field(None, alias="2")

class EditGroupWelcomeMessage(BaleMethod):
    """RPC method `EditGroupWelcomeMessage` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "EditGroupWelcomeMessage"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="2")
    message: Optional[Any] = Field(None, alias="3")

class FetchGroupAdmins(BaleMethod):
    """RPC method `FetchGroupAdmins` on service `Services.GROUPS`.

    Live-verified: `group_out_peer` expects `GroupOutPeer` `{"1": group_id, "2": access_hash}` (no `type` field).
    """

    __service__ = Services.GROUPS.value
    __method__ = "FetchGroupAdmins"
    __returning__ = BaleObject

    group_out_peer: Optional[Any] = Field(None, alias="1")

class GetCanSeeMessages(BaleMethod):
    """RPC method `GetCanSeeMessages` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetCanSeeMessages"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    user_id: Optional[int] = Field(None, alias="2")

class GetGroupDefaultCardNumber(BaleMethod):
    """RPC method `GetGroupDefaultCardNumber` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetGroupDefaultCardNumber"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")

class GetGroupMembersCount(BaleMethod):
    """RPC method `GetGroupMembersCount` on service `Services.GROUPS`.

    Live-verified: `group` expects `GroupOutPeer` `{"1": group_id, "2": access_hash}` (no `type` field).
    """

    __service__ = Services.GROUPS.value
    __method__ = "GetGroupMembersCount"
    __returning__ = BaleObject

    group: Optional[Any] = Field(None, alias="1")

class GetGroupRecommendations(BaleMethod):
    """RPC method `GetGroupRecommendations` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetGroupRecommendations"
    __returning__ = BaleObject

    source: Optional[int] = Field(None, alias="1")

class GetGroupWelcomeMessages(BaleMethod):
    """RPC method `GetGroupWelcomeMessages` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetGroupWelcomeMessages"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")

class GetMutualGroups(BaleMethod):
    """RPC method `GetMutualGroups` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetMutualGroups"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class GetMyGroups(BaleMethod):
    """RPC method `GetMyGroups` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "GetMyGroups"
    __returning__ = BaleObject

    mode: Optional[int] = Field(None, alias="1")
    is_owner: Optional[bool] = Field(None, alias="2")
    filters: Optional[List[Any]] = Field(None, alias="3")

class InviteUser(BaleMethod):
    """RPC method `InviteUser` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "InviteUser"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="4")
    user: Optional[Any] = Field(None, alias="3")
    optimizations: Optional[List[int]] = Field(None, alias="5")
    message_count: Optional[Any] = Field(None, alias="6")

class LoadFullGroups(BaleMethod):
    """RPC method `LoadFullGroups` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "LoadFullGroups"
    __returning__ = BaleObject

    groups: Optional[List[Any]] = Field(None, alias="1")

class LoadGroupAvatars(BaleMethod):
    """RPC method `LoadGroupAvatars` on service `Services.GROUPS`.

    Live-verified: `peer` expects `GroupOutPeer` `{"1": group_id, "2": access_hash}` (no `type` field).
    """

    __service__ = Services.GROUPS.value
    __method__ = "LoadGroupAvatars"
    __returning__ = BaleObject

    peer: Optional[Any] = Field(None, alias="1")

class LoadGroups(BaleMethod):
    """RPC method `LoadGroups` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "LoadGroups"
    __returning__ = BaleObject

    peers: Optional[List[Any]] = Field(None, alias="1")

class RemoveDiscussionGroup(BaleMethod):
    """RPC method `RemoveDiscussionGroup` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "RemoveDiscussionGroup"
    __returning__ = BaleObject

    rid: Optional[int] = Field(None, alias="1")
    channel: Optional[Any] = Field(None, alias="2")

class RemoveGroupAvatar(BaleMethod):
    """RPC method `RemoveGroupAvatar` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "RemoveGroupAvatar"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    rid: Optional[int] = Field(None, alias="4")
    optimizations: Optional[List[int]] = Field(None, alias="5")
    avatar_id: Optional[Any] = Field(None, alias="6")

class SetAvailableReactions(BaleMethod):
    """RPC method `SetAvailableReactions` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetAvailableReactions"
    __returning__ = BaleObject

    group: Optional[Any] = Field(None, alias="1")
    codes: Optional[List[str]] = Field(None, alias="2")

class SetCanSeeHistory(BaleMethod):
    """RPC method `SetCanSeeHistory` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetCanSeeHistory"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    can_see_history: Optional[bool] = Field(None, alias="2")

class SetCanSeeMessages(BaleMethod):
    """RPC method `SetCanSeeMessages` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetCanSeeMessages"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    user_id: Optional[int] = Field(None, alias="2")
    can_see_messages: Optional[bool] = Field(None, alias="3")

class SetDiscussionGroup(BaleMethod):
    """RPC method `SetDiscussionGroup` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetDiscussionGroup"
    __returning__ = BaleObject

    rid: Optional[int] = Field(None, alias="1")
    channel: Optional[Any] = Field(None, alias="2")

class SetMemberCustomTitle(BaleMethod):
    """RPC method `SetMemberCustomTitle` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetMemberCustomTitle"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    member_id: Optional[int] = Field(None, alias="2")
    title: Optional[str] = Field(None, alias="3")

class SetMessageCategories(BaleMethod):
    """RPC method `SetMessageCategories` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetMessageCategories"
    __returning__ = BaleObject

    channel_id: Optional[int] = Field(None, alias="1")
    is_enabled: Optional[bool] = Field(None, alias="2")
    category_info: Optional[List[Any]] = Field(None, alias="3")

class SetSignMessages(BaleMethod):
    """RPC method `SetSignMessages` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetSignMessages"
    __returning__ = BaleObject

    group_peer: Optional[Any] = Field(None, alias="1")
    sign_messages: Optional[bool] = Field(None, alias="2")

class SetSlowMode(BaleMethod):
    """RPC method `SetSlowMode` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetSlowMode"
    __returning__ = BaleObject

    group: Optional[Any] = Field(None, alias="1")
    seconds: Optional[Any] = Field(None, alias="2")

class SetTopics(BaleMethod):
    """RPC method `SetTopics` on service `Services.GROUPS`."""

    __service__ = Services.GROUPS.value
    __method__ = "SetTopics"
    __returning__ = BaleObject

    group_id: Optional[int] = Field(None, alias="1")
    topics_enabled: Optional[bool] = Field(None, alias="2")
    topics_view: Optional[int] = Field(None, alias="3")

__all__ = (
    "AddDiscussionGroupAdmin",
    "CreateGroupWelcomeMessage",
    "DeleteGroupWelcomeMessage",
    "EditGroupAvatar",
    "EditGroupDefaultCardNumber",
    "EditGroupWelcomeMessage",
    "FetchGroupAdmins",
    "GetCanSeeMessages",
    "GetGroupDefaultCardNumber",
    "GetGroupMembersCount",
    "GetGroupRecommendations",
    "GetGroupWelcomeMessages",
    "GetMutualGroups",
    "GetMyGroups",
    "InviteUser",
    "LoadFullGroups",
    "LoadGroupAvatars",
    "LoadGroups",
    "RemoveDiscussionGroup",
    "RemoveGroupAvatar",
    "SetAvailableReactions",
    "SetCanSeeHistory",
    "SetCanSeeMessages",
    "SetDiscussionGroup",
    "SetMemberCustomTitle",
    "SetMessageCategories",
    "SetSignMessages",
    "SetSlowMode",
    "SetTopics",
)
