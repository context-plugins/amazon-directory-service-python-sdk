from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSnapshotResult(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The identifier of the directory snapshot that was deleted."""


class DeleteSnapshotResultDict(TypedDict):
    snapshot_id: NotRequired[str]
