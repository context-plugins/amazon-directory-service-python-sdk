from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDirectoryResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The directory identifier."""


class DeleteDirectoryResultDict(TypedDict):
    directory_id: NotRequired[str]
