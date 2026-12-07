from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSnapshotRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory of which to take a snapshot."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name to apply to the snapshot."""


class CreateSnapshotRequestDict(TypedDict):
    directory_id: str
    name: NotRequired[str]
