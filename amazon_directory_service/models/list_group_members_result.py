from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member import Member, MemberDict


class ListGroupMembersResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """Identifier (ID) of the directory associated with the group."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the group."""

    member_realm: Optional[str] = Field(default=UNSET, alias="MemberRealm")
    """The domain name that's associated with the member."""

    members: Optional[list[Member]] = Field(default=UNSET, alias="Members")
    """The member information that the request returns."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An encoded paging token for paginated calls that can be passed back to retrieve the next page."""


class ListGroupMembersResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    member_realm: NotRequired[str]
    members: NotRequired[list[MemberDict]]
    next_token: NotRequired[str]
