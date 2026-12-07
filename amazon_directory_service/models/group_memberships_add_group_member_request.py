from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMembershipsAddGroupMemberRequest(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the group."""

    member_name: str = Field(alias="MemberName")
    """The SAMAccountName of the user, group, or computer to add as a group member."""

    member_realm: Optional[str] = Field(default=UNSET, alias="MemberRealm")
    """The domain name that's associated with the group member. This parameter is required only when adding a member
    outside of your Managed Microsoft AD domain to a group inside of your Managed Microsoft AD domain. This parameter
    defaults to the Managed Microsoft AD domain. This parameter is case insensitive."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple
    identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request
    that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the
    request succeeds, any future uses of that token will be idempotent for another 8 hours. If you submit a request with
    the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service
    Data returns an Confli"""


class GroupMembershipsAddGroupMemberRequestDict(TypedDict):
    group_name: str
    member_name: str
    member_realm: NotRequired[str]
    client_token: NotRequired[str]
