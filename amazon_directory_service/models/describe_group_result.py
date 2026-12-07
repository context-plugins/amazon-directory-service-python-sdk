from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.group_scope import GroupScopeOrStr
from .enums.group_type import GroupTypeOrStr


class DescribeGroupResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the group."""

    realm: Optional[str] = Field(default=UNSET, alias="Realm")
    """The domain name that's associated with the group."""

    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the group."""

    sam_account_name: Optional[str] = Field(default=UNSET, alias="SAMAccountName")
    """The name of the group."""

    distinguished_name: Optional[str] = Field(default=UNSET, alias="DistinguishedName")
    """The distinguished name of the object."""

    group_type: Optional[GroupTypeOrStr] = Field(default=UNSET, alias="GroupType")
    """The AD group type. For details, see Active Directory security group type."""

    group_scope: Optional[GroupScopeOrStr] = Field(default=UNSET, alias="GroupScope")
    """The scope of the AD group. For details, see Active Directory security groups."""

    other_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OtherAttributes")
    """The attribute values that are returned for the attribute names that are included in the request."""


class DescribeGroupResultDict(TypedDict):
    directory_id: NotRequired[str]
    realm: NotRequired[str]
    sid: NotRequired[str]
    sam_account_name: NotRequired[str]
    distinguished_name: NotRequired[str]
    group_type: NotRequired[GroupTypeOrStr]
    group_scope: NotRequired[GroupScopeOrStr]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
