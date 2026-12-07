from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_domain_controller import StatusDomainControllerOrStr


class DomainController(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """Identifier of the directory where the domain controller resides."""

    domain_controller_id: Optional[str] = Field(default=UNSET, alias="DomainControllerId")
    """Identifies a specific domain controller in the directory."""

    dns_ip_addr: Optional[str] = Field(default=UNSET, alias="DnsIpAddr")
    """The IP address of the domain controller."""

    dns_ipv6_addr: Optional[str] = Field(default=UNSET, alias="DnsIpv6Addr")
    """The IPv6 address of the domain controller."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the VPC that contains the domain controller."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """Identifier of the subnet in the VPC that contains the domain controller."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the domain controller is located."""

    status: Optional[StatusDomainControllerOrStr] = Field(default=UNSET, alias="Status")
    """The status of the domain controller."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A description of the domain controller state."""

    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """Specifies when the domain controller was created."""

    status_last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusLastUpdatedDateTime")
    """The date and time that the status was last updated."""


class DomainControllerDict(TypedDict):
    directory_id: NotRequired[str]
    domain_controller_id: NotRequired[str]
    dns_ip_addr: NotRequired[str]
    dns_ipv6_addr: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    availability_zone: NotRequired[str]
    status: NotRequired[StatusDomainControllerOrStr]
    status_reason: NotRequired[str]
    launch_time: NotRequired[RFC3339DateTime]
    status_last_updated_date_time: NotRequired[RFC3339DateTime]
