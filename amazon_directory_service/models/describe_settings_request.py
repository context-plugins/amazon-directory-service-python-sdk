from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_describe_settings_request import StatusDescribeSettingsRequestOrStr


class DescribeSettingsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to retrieve information."""

    status: Optional[StatusDescribeSettingsRequestOrStr] = Field(default=UNSET, alias="Status")
    """The status of the directory settings for which to retrieve information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeSettingsResult.NextToken value from a previous call to DescribeSettings. Pass null if this is the
    first call."""


class DescribeSettingsRequestDict(TypedDict):
    directory_id: str
    status: NotRequired[StatusDescribeSettingsRequestOrStr]
    next_token: NotRequired[str]
