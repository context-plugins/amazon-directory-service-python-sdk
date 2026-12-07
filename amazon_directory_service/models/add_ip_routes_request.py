from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_route import IpRoute, IpRouteDict


class AddIpRoutesRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier (ID) of the directory to which to add the address block."""

    ip_routes: list[IpRoute] = Field(alias="IpRoutes")
    """IP address blocks, using CIDR format, of the traffic to route. This is often the IP address block of the DNS
    server used for your self-managed domain."""

    update_security_group_for_directory_controllers: Optional[bool] = Field(
        default=UNSET, alias="UpdateSecurityGroupForDirectoryControllers"
    )
    """If set to true, updates the inbound and outbound rules of the security group that has the description: "Amazon
    Web Services created security group for directory ID directory controllers." Following are the new rules: Inbound:
    Type: Custom UDP Rule, Protocol: UDP, Range: 88, Source: Managed Microsoft AD VPC IPv4 CIDR Type: Custom UDP Rule,
    Protocol: UDP, Range: 123, Source: Managed Microsoft AD VPC IPv4 CIDR Type: Custom UDP Rule, Protocol: UDP, Range:
    138, Source: Managed Microsoft AD VPC IPv4 CIDR Type: Custom UDP Rule, Protocol: UDP, Range: 389, Source: Managed
    Microsoft AD VPC IPv4 CIDR Typ"""


class AddIpRoutesRequestDict(TypedDict):
    directory_id: str
    ip_routes: list[IpRouteDict]
    update_security_group_for_directory_controllers: NotRequired[bool]
