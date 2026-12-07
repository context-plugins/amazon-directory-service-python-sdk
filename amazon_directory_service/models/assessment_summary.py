from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssessmentSummary(SdkBaseModel):
    assessment_id: Optional[str] = Field(default=UNSET, alias="AssessmentId")
    """The unique identifier of the directory assessment."""

    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory associated with this assessment."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The fully qualified domain name (FQDN) of the Active Directory domain being assessed."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time when the assessment was initiated."""

    last_update_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDateTime")
    """The date and time when the assessment status was last updated."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the assessment. Valid values include SUCCESS, FAILED, PENDING, and IN_PROGRESS."""

    customer_dns_ips: Optional[list[str]] = Field(default=UNSET, alias="CustomerDnsIps")
    """The IP addresses of the DNS servers or domain controllers in your self-managed AD environment."""

    report_type: Optional[str] = Field(default=UNSET, alias="ReportType")
    """The type of assessment report generated. Valid values include CUSTOMER and SYSTEM."""


class AssessmentSummaryDict(TypedDict):
    assessment_id: NotRequired[str]
    directory_id: NotRequired[str]
    dns_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_date_time: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    customer_dns_ips: NotRequired[list[str]]
    report_type: NotRequired[str]
