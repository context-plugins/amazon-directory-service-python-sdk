from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .setting_entry import SettingEntry, SettingEntryDict


class DescribeSettingsResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory."""

    setting_entries: Optional[list[SettingEntry]] = Field(default=UNSET, alias="SettingEntries")
    """The list of SettingEntry objects that were retrieved. It is possible that this list contains less than the number
    of items specified in the Limit member of the request. This occurs if there are less than the requested number of
    items left to retrieve, or if the limitations of the operation have been exceeded."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, token that indicates that more results are available. Pass this value for the NextToken parameter in
    a subsequent call to DescribeSettings to retrieve the next set of items."""


class DescribeSettingsResultDict(TypedDict):
    directory_id: NotRequired[str]
    setting_entries: NotRequired[list[SettingEntryDict]]
    next_token: NotRequired[str]
