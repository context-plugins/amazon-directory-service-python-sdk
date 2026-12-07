from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.request_detailed_status import RequestDetailedStatusOrStr
from .enums.request_status import RequestStatusOrStr


class SettingEntry(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type, or category, of a directory setting. Similar settings have the same type. For example, Protocol,
    Cipher, or Certificate-Based Authentication."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the directory setting. For example: TLS_1_0"""

    allowed_values: Optional[str] = Field(default=UNSET, alias="AllowedValues")
    """The valid range of values for the directory setting. These values depend on the DataType of your directory."""

    applied_value: Optional[str] = Field(default=UNSET, alias="AppliedValue")
    """The value of the directory setting that is applied to the directory."""

    requested_value: Optional[str] = Field(default=UNSET, alias="RequestedValue")
    """The value that was last requested for the directory setting."""

    request_status: Optional[RequestStatusOrStr] = Field(default=UNSET, alias="RequestStatus")
    """The overall status of the request to update the directory setting request. If the directory setting is deployed
    in more than one region, and the request fails in any region, the overall status is Failed."""

    request_detailed_status: Optional[dict[str, RequestDetailedStatusOrStr]] = Field(
        default=UNSET, alias="RequestDetailedStatus"
    )
    """Details about the status of the request to update the directory setting. If the directory setting is deployed in
    more than one region, status is returned for the request in each region where the setting is deployed."""

    request_status_message: Optional[str] = Field(default=UNSET, alias="RequestStatusMessage")
    """The last status message for the directory status request."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time when the directory setting was last updated."""

    last_requested_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastRequestedDateTime")
    """The date and time when the request to update a directory setting was last submitted."""

    data_type: Optional[str] = Field(default=UNSET, alias="DataType")
    """The data type of a directory setting. This is used to define the AllowedValues of a setting. For example a data
    type can be Boolean, DurationInSeconds, or Enum."""


class SettingEntryDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    allowed_values: NotRequired[str]
    applied_value: NotRequired[str]
    requested_value: NotRequired[str]
    request_status: NotRequired[RequestStatusOrStr]
    request_detailed_status: NotRequired[dict[str, RequestDetailedStatusOrStr]]
    request_status_message: NotRequired[str]
    last_updated_date_time: NotRequired[RFC3339DateTime]
    last_requested_date_time: NotRequired[RFC3339DateTime]
    data_type: NotRequired[str]
