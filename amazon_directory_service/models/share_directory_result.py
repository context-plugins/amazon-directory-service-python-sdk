from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ShareDirectoryResult(SdkBaseModel):
    shared_directory_id: Optional[str] = Field(default=UNSET, alias="SharedDirectoryId")
    """Identifier of the directory that is stored in the directory consumer account that is shared from the specified
    directory (DirectoryId)."""


class ShareDirectoryResultDict(TypedDict):
    shared_directory_id: NotRequired[str]
