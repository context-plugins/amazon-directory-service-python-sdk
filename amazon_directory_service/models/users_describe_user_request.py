from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsersDescribeUserRequest(SdkBaseModel):
    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the user."""

    other_attributes: Optional[list[str]] = Field(default=UNSET, alias="OtherAttributes")
    """One or more attribute names to be returned for the user. A key is an attribute name, and the value is a list of
    maps. For a list of supported attributes, see Directory Service Data Attributes."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the user. This parameter is optional, so you can return users outside your
    Managed Microsoft AD domain. When no value is defined, only your Managed Microsoft AD users are returned. This value
    is case insensitive."""


class UsersDescribeUserRequestDict(TypedDict):
    sam_account_name: str
    other_attributes: NotRequired[list[str]]
    realm: NotRequired[str]
