from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Assessment(SdkBaseModel):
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

    status_code: Optional[str] = Field(default=UNSET, alias="StatusCode")
    """A detailed status code providing additional information about the assessment state."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A human-readable description of the current assessment status, including any error details or progress
    information."""

    customer_dns_ips: Optional[list[str]] = Field(default=UNSET, alias="CustomerDnsIps")
    """The IP addresses of the DNS servers or domain controllers in your self-managed AD environment."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Contains Amazon VPC information for the StartADAssessment operation."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet identifiers in the Amazon VPC in which the hybrid directory is created."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The security groups identifiers attached to the network interfaces."""

    self_managed_instance_ids: Optional[list[str]] = Field(default=UNSET, alias="SelfManagedInstanceIds")
    """The identifiers of the self-managed AD instances used to perform the assessment."""

    report_type: Optional[str] = Field(default=UNSET, alias="ReportType")
    """The type of assessment report generated. Valid values are CUSTOMER and SYSTEM."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the assessment framework used to evaluate your self-managed AD environment."""


class AssessmentDict(TypedDict):
    assessment_id: NotRequired[str]
    directory_id: NotRequired[str]
    dns_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_date_time: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    status_code: NotRequired[str]
    status_reason: NotRequired[str]
    customer_dns_ips: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    self_managed_instance_ids: NotRequired[list[str]]
    report_type: NotRequired[str]
    version: NotRequired[str]
