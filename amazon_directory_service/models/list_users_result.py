from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_summary import UserSummary, UserSummaryDict


class ListUsersResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the user."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain that's associated with the user."""

    users: Optional[list[UserSummary]] = Field(default=UNSET, alias="Users")
    """The user information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class ListUsersResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    users: NotRequired[list[UserSummaryDict]]
    next_token: NotRequired[str]
