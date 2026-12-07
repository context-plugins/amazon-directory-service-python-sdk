from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class CreateComputerRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory in which to create the computer account."""

    computer_name: str = Field(alias="ComputerName")
    """The name of the computer account."""

    password: str = Field(alias="Password")
    """A one-time password that is used to join the computer to the directory. You should generate a random, strong
    password to use for this parameter."""

    organizational_unit_distinguished_name: Optional[str] = Field(
        default=UNSET, alias="OrganizationalUnitDistinguishedName"
    )
    """The fully-qualified distinguished name of the organizational unit to place the computer account in."""

    computer_attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="ComputerAttributes")
    """An array of Attribute objects that contain any LDAP attributes to apply to the computer account."""


class CreateComputerRequestDict(TypedDict):
    directory_id: str
    computer_name: str
    password: str
    organizational_unit_distinguished_name: NotRequired[str]
    computer_attributes: NotRequired[list[AttributeDict]]
