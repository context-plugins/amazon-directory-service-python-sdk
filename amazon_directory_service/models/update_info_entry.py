from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_update_info_entry import StatusUpdateInfoEntryOrStr
from .update_value import UpdateValue, UpdateValueDict


class UpdateInfoEntry(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The name of the Region."""

    status: Optional[StatusUpdateInfoEntryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the update performed on the directory."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current status of the update type activity."""

    initiated_by: Optional[str] = Field(default=UNSET, alias="InitiatedBy")
    """This specifies if the update was initiated by the customer or by the service team."""

    new_value: Optional[UpdateValue] = Field(default=UNSET, alias="NewValue")
    previous_value: Optional[UpdateValue] = Field(default=UNSET, alias="PreviousValue")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start time of the UpdateDirectorySetup for the particular type."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The last updated date and time of a particular directory setting."""


class UpdateInfoEntryDict(TypedDict):
    region: NotRequired[str]
    status: NotRequired[StatusUpdateInfoEntryOrStr]
    status_reason: NotRequired[str]
    initiated_by: NotRequired[str]
    new_value: NotRequired[UpdateValueDict]
    previous_value: NotRequired[UpdateValueDict]
    start_time: NotRequired[RFC3339DateTime]
    last_updated_date_time: NotRequired[RFC3339DateTime]
