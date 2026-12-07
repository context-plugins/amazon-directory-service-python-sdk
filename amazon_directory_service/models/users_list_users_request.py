from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsersListUsersRequest(SdkBaseModel):
    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the user. This parameter is optional, so you can return users outside of
    your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD users are returned. This
    value is case insensitive."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned per request."""


class UsersListUsersRequestDict(TypedDict):
    realm: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
