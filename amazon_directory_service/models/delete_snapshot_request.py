from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSnapshotRequest(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The identifier of the directory snapshot to be deleted."""


class DeleteSnapshotRequestDict(TypedDict):
    snapshot_id: str
