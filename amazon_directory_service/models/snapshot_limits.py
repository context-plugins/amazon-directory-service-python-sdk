from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnapshotLimits(SdkBaseModel):
    manual_snapshots_limit: Optional[int] = Field(default=UNSET, alias="ManualSnapshotsLimit")
    """The maximum number of manual snapshots allowed."""

    manual_snapshots_current_count: Optional[int] = Field(default=UNSET, alias="ManualSnapshotsCurrentCount")
    """The current number of manual snapshots of the directory."""

    manual_snapshots_limit_reached: Optional[bool] = Field(default=UNSET, alias="ManualSnapshotsLimitReached")
    """Indicates if the manual snapshot limit has been reached."""


class SnapshotLimitsDict(TypedDict):
    manual_snapshots_limit: NotRequired[int]
    manual_snapshots_current_count: NotRequired[int]
    manual_snapshots_limit_reached: NotRequired[bool]
