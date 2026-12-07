from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RestoreFromSnapshotRequest(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The identifier of the snapshot to restore from."""


class RestoreFromSnapshotRequestDict(TypedDict):
    snapshot_id: str
