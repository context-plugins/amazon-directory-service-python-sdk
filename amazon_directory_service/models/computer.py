from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class Computer(SdkBaseModel):
    computer_id: Optional[str] = Field(default=UNSET, alias="ComputerId")
    """The identifier of the computer."""

    computer_name: Optional[str] = Field(default=UNSET, alias="ComputerName")
    """The computer name."""

    computer_attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="ComputerAttributes")
    """An array of Attribute objects containing the LDAP attributes that belong to the computer account."""


class ComputerDict(TypedDict):
    computer_id: NotRequired[str]
    computer_name: NotRequired[str]
    computer_attributes: NotRequired[list[AttributeDict]]
