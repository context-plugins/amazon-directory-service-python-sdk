from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_info_entry import UpdateInfoEntry, UpdateInfoEntryDict


class DescribeUpdateDirectoryResult(SdkBaseModel):
    update_activities: Optional[list[UpdateInfoEntry]] = Field(default=UNSET, alias="UpdateActivities")
    """The list of update activities on a directory for the requested update type."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter."""


class DescribeUpdateDirectoryResultDict(TypedDict):
    update_activities: NotRequired[list[UpdateInfoEntryDict]]
    next_token: NotRequired[str]
