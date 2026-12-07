from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.group_scope_group import GroupScopeGroupOrStr
from .enums.group_type import GroupTypeOrStr


class Group(SdkBaseModel):
    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the group."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    distinguished_name: Optional[str] = Field(default=UNSET, alias="DistinguishedName")
    """The distinguished name of the object."""

    group_type: Optional[GroupTypeOrStr] = Field(default=UNSET, alias="GroupType")
    """The AD group type. For details, see Active Directory security group type."""

    group_scope: Optional[GroupScopeGroupOrStr] = Field(default=UNSET, alias="GroupScope")
    """The scope of the AD group. For details, see Active Directory security groups"""

    other_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OtherAttributes")
    """An expression of one or more attributes, data types, and the values of a group."""


class GroupDict(TypedDict):
    sid: NotRequired[str]
    sam_account_name: str
    distinguished_name: NotRequired[str]
    group_type: NotRequired[GroupTypeOrStr]
    group_scope: NotRequired[GroupScopeGroupOrStr]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
