from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class User(SdkBaseModel):
    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the user."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the user."""

    distinguished_name: Optional[str] = Field(default=UNSET, alias="DistinguishedName")
    """The distinguished name of the object."""

    user_principal_name: Optional[str] = Field(default=UNSET, alias="UserPrincipalName")
    """The UPN that is an internet-style login name for a user and based on the internet standard RFC 822. The UPN is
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
    """An expression that includes one or more attributes, data types, and values of a user."""


class UserDict(TypedDict):
    sid: NotRequired[str]
    sam_account_name: str
    distinguished_name: NotRequired[str]
    user_principal_name: NotRequired[str]
    email_address: NotRequired[str]
    given_name: NotRequired[str]
    surname: NotRequired[str]
    enabled: NotRequired[bool]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
