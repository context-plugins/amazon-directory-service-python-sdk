from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group import Group, GroupDict


class SearchGroupsResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the group."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain that's associated with the group."""

    groups: Optional[list[Group]] = Field(default=UNSET, alias="Groups")
    """The group information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class SearchGroupsResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    groups: NotRequired[list[GroupDict]]
    next_token: NotRequired[str]
