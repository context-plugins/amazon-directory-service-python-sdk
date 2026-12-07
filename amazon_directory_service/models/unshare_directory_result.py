from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnshareDirectoryResult(SdkBaseModel):
    shared_directory_id: Optional[str] = Field(default=UNSET, alias="SharedDirectoryId")
    """Identifier of the directory stored in the directory consumer account that is to be unshared from the specified
    directory (DirectoryId)."""


class UnshareDirectoryResultDict(TypedDict):
    shared_directory_id: NotRequired[str]
