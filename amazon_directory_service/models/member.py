from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.member_type import MemberTypeOrStr


class Member(SdkBaseModel):
    sid: str = Field(alias="SID")
    """The unique security identifier (SID) of the group member."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group member."""

    member_type: MemberTypeOrStr = Field(alias="MemberType")
    """The AD type of the member object."""


class MemberDict(TypedDict):
    sid: str
    sam_account_name: str
    member_type: MemberTypeOrStr
