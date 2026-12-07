from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot import Snapshot, SnapshotDict


class DescribeSnapshotsResult(SdkBaseModel):
    snapshots: Optional[list[Snapshot]] = Field(default=UNSET, alias="Snapshots")
    """The list of Snapshot objects that were retrieved. It is possible that this list contains less than the number of
    items specified in the Limit member of the request. This occurs if there are less than the requested number of items
    left to retrieve, or if the limitations of the operation have been exceeded."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value in the NextToken member of a subsequent call to
    DescribeSnapshots."""


class DescribeSnapshotsResultDict(TypedDict):
    snapshots: NotRequired[list[SnapshotDict]]
    next_token: NotRequired[str]
