from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectSharedDirectoryResult(SdkBaseModel):
    shared_directory_id: Optional[str] = Field(default=UNSET, alias="SharedDirectoryId")
    """Identifier of the shared directory in the directory consumer account."""


class RejectSharedDirectoryResultDict(TypedDict):
    shared_directory_id: NotRequired[str]
