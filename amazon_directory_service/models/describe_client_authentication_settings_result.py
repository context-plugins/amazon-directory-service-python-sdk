from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_authentication_setting_info import ClientAuthenticationSettingInfo, ClientAuthenticationSettingInfoDict


class DescribeClientAuthenticationSettingsResult(SdkBaseModel):
    client_authentication_settings_info: Optional[list[ClientAuthenticationSettingInfo]] = Field(
        default=UNSET, alias="ClientAuthenticationSettingsInfo"
    )
    """Information about the type of client authentication for the specified directory. The following information is
    retrieved: The date and time when the status of the client authentication type was last updated, whether the client
    authentication type is enabled or disabled, and the type of client authentication."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used to retrieve the client authentication settings if the number of setting types exceeds page
    limit and there is another page."""


class DescribeClientAuthenticationSettingsResultDict(TypedDict):
    client_authentication_settings_info: NotRequired[list[ClientAuthenticationSettingInfoDict]]
    next_token: NotRequired[str]
