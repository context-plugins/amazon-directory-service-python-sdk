from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGroupResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory that's associated with the group."""

    sam_account_name: Optional[str] = Field(default=UNSET, alias="SAMAccountName")
    """The name of the group."""

    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the group."""


class CreateGroupResultDict(TypedDict):
    directory_id: NotRequired[str]
    sam_account_name: NotRequired[str]
    sid: NotRequired[str]
