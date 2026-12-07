from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class DescribeUserResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the user."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the user."""

    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the user."""

    sam_account_name: Optional[str] = Field(default=UNSET, alias="SAMAccountName")
    """The name of the user."""

    distinguished_name: Optional[str] = Field(default=UNSET, alias="DistinguishedName")
    """The distinguished name of the object."""

    user_principal_name: Optional[str] = Field(default=UNSET, alias="UserPrincipalName")
    """The UPN that is an Internet-style login name for a user and is based on the Internet standard RFC 822. The UPN is
    shorter than the distinguished name and easier to remember."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The email address of the user."""

    given_name: Optional[str] = Field(default=UNSET, alias="GivenName")
    """The first name of the user."""

    surname: Optional[str] = Field(default=UNSET, alias="Surname")
    """The last name of the user."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether the user account is active."""

    other_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OtherAttributes")
    """The attribute values that are returned for the attribute names that are included in the request. Attribute names
    are case insensitive."""


class DescribeUserResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    sid: NotRequired[str]
    sam_account_name: NotRequired[str]
    distinguished_name: NotRequired[str]
    user_principal_name: NotRequired[str]
    email_address: NotRequired[str]
    given_name: NotRequired[str]
    surname: NotRequired[str]
    enabled: NotRequired[bool]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
