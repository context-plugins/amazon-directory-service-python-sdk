from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_summary import GroupSummary, GroupSummaryDict


class ListGroupsForMemberResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the member."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain that's associated with the group."""

    member_realm: Optional[str] = Field(default=UNSET, alias="MemberRealm")
    """The domain that's associated with the member."""

    groups: Optional[list[GroupSummary]] = Field(default=UNSET, alias="Groups")
    """The group information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class ListGroupsForMemberResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    member_realm: NotRequired[str]
    groups: NotRequired[list[GroupSummaryDict]]
    next_token: NotRequired[str]
