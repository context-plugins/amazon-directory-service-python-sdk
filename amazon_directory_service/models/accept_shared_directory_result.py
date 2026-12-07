from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shared_directory import SharedDirectory, SharedDirectoryDict


class AcceptSharedDirectoryResult(SdkBaseModel):
    shared_directory: Optional[SharedDirectory] = Field(default=UNSET, alias="SharedDirectory")


class AcceptSharedDirectoryResultDict(TypedDict):
    shared_directory: NotRequired[SharedDirectoryDict]
