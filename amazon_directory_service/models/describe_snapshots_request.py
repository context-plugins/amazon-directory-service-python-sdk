from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSnapshotsRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory for which to retrieve snapshot information."""

    snapshot_ids: Optional[list[str]] = Field(default=UNSET, alias="SnapshotIds")
    """A list of identifiers of the snapshots to obtain the information for. If this member is null or empty, all
    snapshots are returned using the Limit and NextToken members."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeSnapshotsResult.NextToken value from a previous call to DescribeSnapshots. Pass null if this is the
    first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of objects to return."""


class DescribeSnapshotsRequestDict(TypedDict):
    directory_id: NotRequired[str]
    snapshot_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
