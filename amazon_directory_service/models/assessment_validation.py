from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssessmentValidation(SdkBaseModel):
    category: Optional[str] = Field(default=UNSET, alias="Category")
    """The category of the validation test."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the specific validation test performed within the category."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The result status of the validation test. Valid values include SUCCESS, FAILED, PENDING, and IN_PROGRESS."""

    status_code: Optional[str] = Field(default=UNSET, alias="StatusCode")
    """A detailed status code providing additional information about the validation result."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A human-readable description of the validation result, including any error details or recommendations."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time when the validation test was started."""

    last_update_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDateTime")
    """The date and time when the validation test was completed or last updated."""


class AssessmentValidationDict(TypedDict):
    category: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    status_code: NotRequired[str]
    status_reason: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_date_time: NotRequired[RFC3339DateTime]
