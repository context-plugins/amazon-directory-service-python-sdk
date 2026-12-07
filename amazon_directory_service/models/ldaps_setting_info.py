from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ldaps_status import LdapsStatusOrStr


class LdapsSettingInfo(SdkBaseModel):
    ldaps_status: Optional[LdapsStatusOrStr] = Field(default=UNSET, alias="LDAPSStatus")
    """The state of the LDAPS settings."""

    ldaps_status_reason: Optional[str] = Field(default=UNSET, alias="LDAPSStatusReason")
    """Describes a state change for LDAPS."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time when the LDAPS settings were last updated."""


class LdapsSettingInfoDict(TypedDict):
    ldaps_status: NotRequired[LdapsStatusOrStr]
    ldaps_status_reason: NotRequired[str]
    last_updated_date_time: NotRequired[RFC3339DateTime]
