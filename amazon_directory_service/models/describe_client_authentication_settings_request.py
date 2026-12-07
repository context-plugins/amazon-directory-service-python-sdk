from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_describe_client_authentication_settings_request import (
    TypeDescribeClientAuthenticationSettingsRequestOrStr,
)


class DescribeClientAuthenticationSettingsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to retrieve information."""

    type_: Optional[TypeDescribeClientAuthenticationSettingsRequestOrStr] = Field(default=UNSET, alias="Type")
    """The type of client authentication for which to retrieve information. If no type is specified, a list of all
    client authentication types that are supported for the specified directory is retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeClientAuthenticationSettingsResult.NextToken value from a previous call to
    DescribeClientAuthenticationSettings. Pass null if this is the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to return. If this value is zero, the maximum number of items is specified by the
    limitations of the operation."""


class DescribeClientAuthenticationSettingsRequestDict(TypedDict):
    directory_id: str
    type_: NotRequired[TypeDescribeClientAuthenticationSettingsRequestOrStr]
    next_token: NotRequired[str]
    limit: NotRequired[int]
