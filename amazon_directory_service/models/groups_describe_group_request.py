from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupsDescribeGroupRequest(SdkBaseModel):
    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the group. This parameter is optional, so you can return groups outside of
    your Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD groups are returned. This
    value is case insensitive."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    other_attributes: Optional[list[str]] = Field(default=UNSET, alias="OtherAttributes")
    """One or more attributes to be returned for the group. For a list of supported attributes, see Directory Service
    Data Attributes."""


class GroupsDescribeGroupRequestDict(TypedDict):
    realm: NotRequired[str]
    sam_account_name: str
    other_attributes: NotRequired[list[str]]
