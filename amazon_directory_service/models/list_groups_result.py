from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_summary import GroupSummary, GroupSummaryDict


class ListGroupsResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the group."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name associated with the group."""

    groups: Optional[list[GroupSummary]] = Field(default=UNSET, alias="Groups")
    """The group information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class ListGroupsResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    groups: NotRequired[list[GroupSummaryDict]]
    next_token: NotRequired[str]
