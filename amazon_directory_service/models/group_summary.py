from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.group_scope import GroupScopeOrStr
from .enums.group_type import GroupTypeOrStr


class GroupSummary(SdkBaseModel):
    sid: str = Field(alias="SID")
    """The unique security identifier (SID) of the group."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    group_type: GroupTypeOrStr = Field(alias="GroupType")
    """The AD group type. For details, see Active Directory security group type."""

    group_scope: GroupScopeOrStr = Field(alias="GroupScope")
    """The scope of the AD group. For details, see Active Directory security groups."""


class GroupSummaryDict(TypedDict):
    sid: str
    sam_account_name: str
    group_type: GroupTypeOrStr
    group_scope: GroupScopeOrStr
