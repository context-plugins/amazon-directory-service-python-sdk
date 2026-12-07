from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMembershipsListGroupsForMemberRequest(SdkBaseModel):
    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the group. This parameter is optional, so you can return groups outside of
    your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned. This
    value is case insensitive and defaults to your Managed Microsoft AD domain."""

    member_realm: Optional[str] = Field(default=UNSET, alias="MemberRealm")
    """The domain name that's associated with the group member. This parameter is optional, so you can limit your
    results to the group members in a specific domain. This parameter is case insensitive and defaults to Realm"""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The SAMAccountName of the user, group, or computer that's a member of the group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned per request."""


class GroupMembershipsListGroupsForMemberRequestDict(TypedDict):
    realm: NotRequired[str]
    member_realm: NotRequired[str]
    sam_account_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
