from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_directory_service_operations_api import StatusAwsDirectoryServiceOperationsApiOrStr
from .hybrid_update_value import HybridUpdateValue, HybridUpdateValueDict


class HybridUpdateInfoEntry(SdkBaseModel):
    status: Optional[StatusAwsDirectoryServiceOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the update activity. Valid values include UPDATED, UPDATING, and UPDATE_FAILED."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A human-readable description of the update status, including any error details or progress information."""

    initiated_by: Optional[str] = Field(default=UNSET, alias="InitiatedBy")
    """Specifies if the update was initiated by the customer or Amazon Web Services."""

    new_value: Optional[HybridUpdateValue] = Field(default=UNSET, alias="NewValue")
    previous_value: Optional[HybridUpdateValue] = Field(default=UNSET, alias="PreviousValue")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time when the update activity was initiated."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time when the update activity status was last updated."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="AssessmentId")
    """The identifier of the assessment performed to validate this update configuration."""


class HybridUpdateInfoEntryDict(TypedDict):
    status: NotRequired[StatusAwsDirectoryServiceOperationsApiOrStr]
    status_reason: NotRequired[str]
    initiated_by: NotRequired[str]
    new_value: NotRequired[HybridUpdateValueDict]
    previous_value: NotRequired[HybridUpdateValueDict]
    start_time: NotRequired[RFC3339DateTime]
    last_updated_date_time: NotRequired[RFC3339DateTime]
    assessment_id: NotRequired[str]
