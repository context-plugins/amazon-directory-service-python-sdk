from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMembershipsListGroupMembersRequest(SdkBaseModel):
    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the group. This parameter is optional, so you can return members from a
    group outside of your Managed Microsoft AD domain. When no value is defined, only members of your Managed Microsoft
    AD groups are returned. This value is case insensitive."""

    member_realm: Optional[str] = Field(default=UNSET, alias="MemberRealm")
    """The domain name that's associated with the group member. This parameter defaults to the Managed Microsoft AD
    domain. This parameter is optional and case insensitive."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned per request."""


class GroupMembershipsListGroupMembersRequestDict(TypedDict):
    realm: NotRequired[str]
    member_realm: NotRequired[str]
    sam_account_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
