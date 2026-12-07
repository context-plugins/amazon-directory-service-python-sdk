from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class UsersCreateUserRequest(SdkBaseModel):
    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the user."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The email address of the user."""

    given_name: Optional[str] = Field(default=UNSET, alias="GivenName")
    """The first name of the user."""

    surname: Optional[str] = Field(default=UNSET, alias="Surname")
    """The last name of the user."""

    other_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OtherAttributes")
    """An expression that defines one or more attribute names with the data type and value of each attribute. A key is
    an attribute name, and the value is a list of maps. For a list of supported attributes, see Directory Service Data
    Attributes. Attribute names are case insensitive."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple
    identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request
    that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the
    request succeeds, any future uses of that token will be idempotent for another 8 hours. If you submit a request with
    the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service
    Data returns an Confli"""


class UsersCreateUserRequestDict(TypedDict):
    sam_account_name: str
    email_address: NotRequired[str]
    given_name: NotRequired[str]
    surname: NotRequired[str]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
    client_token: NotRequired[str]
