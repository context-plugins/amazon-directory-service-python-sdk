from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user import User, UserDict


class SearchUsersResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory where the address block is added."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain that's associated with the user."""

    users: Optional[list[User]] = Field(default=UNSET, alias="Users")
    """The user information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class SearchUsersResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    users: NotRequired[list[UserDict]]
    next_token: NotRequired[str]
