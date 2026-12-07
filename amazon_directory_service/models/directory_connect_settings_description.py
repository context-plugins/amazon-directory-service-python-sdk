from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryConnectSettingsDescription(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the VPC that the AD Connector is in."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet identifiers in the VPC that the AD Connector is in."""

    customer_user_name: Optional[str] = Field(default=UNSET, alias="CustomerUserName")
    """The user name of the service account in your self-managed directory."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The security group identifier for the AD Connector directory."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones that the directory is in."""

    connect_ips: Optional[list[str]] = Field(default=UNSET, alias="ConnectIps")
    """The IP addresses of the AD Connector servers."""

    connect_ips_v6: Optional[list[str]] = Field(default=UNSET, alias="ConnectIpsV6")
    """The IPv6 addresses of the AD Connector servers."""


class DirectoryConnectSettingsDescriptionDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    customer_user_name: NotRequired[str]
    security_group_id: NotRequired[str]
    availability_zones: NotRequired[list[str]]
    connect_ips: NotRequired[list[str]]
    connect_ips_v6: NotRequired[list[str]]
