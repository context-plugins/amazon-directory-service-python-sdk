from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ldaps_setting_info import LdapsSettingInfo, LdapsSettingInfoDict


class DescribeLdapsSettingsResult(SdkBaseModel):
    ldaps_settings_info: Optional[list[LdapsSettingInfo]] = Field(default=UNSET, alias="LDAPSSettingsInfo")
    """Information about LDAP security for the specified directory, including status of enablement, state last updated
    date time, and the reason for the state."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used to retrieve the LDAPS settings if the number of setting types exceeds page limit and there is
    another page."""


class DescribeLdapsSettingsResultDict(TypedDict):
    ldaps_settings_info: NotRequired[list[LdapsSettingInfoDict]]
    next_token: NotRequired[str]
