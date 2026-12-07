from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUserResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier (ID) of the directory where the address block is added."""

    sid: Optional[str] = Field(default=UNSET, alias="SID")
    """The unique security identifier (SID) of the user."""

    sam_account_name: Optional[str] = Field(default=UNSET, alias="SAMAccountName")
    """The name of the user."""


class CreateUserResultDict(TypedDict):
    directory_id: NotRequired[str]
    sid: NotRequired[str]
    sam_account_name: NotRequired[str]
