from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_snapshot import StatusSnapshotOrStr
from .enums.type_snapshot import TypeSnapshotOrStr


class Snapshot(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The directory identifier."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot identifier."""

    type_: Optional[TypeSnapshotOrStr] = Field(default=UNSET, alias="Type")
    """The snapshot type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The descriptive name of the snapshot."""

    status: Optional[StatusSnapshotOrStr] = Field(default=UNSET, alias="Status")
    """The snapshot status."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time that the snapshot was taken."""


class SnapshotDict(TypedDict):
    directory_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    type_: NotRequired[TypeSnapshotOrStr]
    name: NotRequired[str]
    status: NotRequired[StatusSnapshotOrStr]
    start_time: NotRequired[RFC3339DateTime]
