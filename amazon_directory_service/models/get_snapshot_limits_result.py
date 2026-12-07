from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot_limits import SnapshotLimits, SnapshotLimitsDict


class GetSnapshotLimitsResult(SdkBaseModel):
    snapshot_limits: Optional[SnapshotLimits] = Field(default=UNSET, alias="SnapshotLimits")


class GetSnapshotLimitsResultDict(TypedDict):
    snapshot_limits: NotRequired[SnapshotLimitsDict]
