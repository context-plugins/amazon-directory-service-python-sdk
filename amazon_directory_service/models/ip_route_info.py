from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ip_route_status_msg import IpRouteStatusMsgOrStr


class IpRouteInfo(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """Identifier (ID) of the directory associated with the IP addresses."""

    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """IP address block in the IpRoute."""

    cidr_ipv6: Optional[str] = Field(default=UNSET, alias="CidrIpv6")
    """IPv6 address block in the IpRoute."""

    ip_route_status_msg: Optional[IpRouteStatusMsgOrStr] = Field(default=UNSET, alias="IpRouteStatusMsg")
    """The status of the IP address block."""

    added_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AddedDateTime")
    """The date and time the address block was added to the directory."""

    ip_route_status_reason: Optional[str] = Field(default=UNSET, alias="IpRouteStatusReason")
    """The reason for the IpRouteStatusMsg."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the IpRouteInfo."""


class IpRouteInfoDict(TypedDict):
    directory_id: NotRequired[str]
    cidr_ip: NotRequired[str]
    cidr_ipv6: NotRequired[str]
    ip_route_status_msg: NotRequired[IpRouteStatusMsgOrStr]
    added_date_time: NotRequired[RFC3339DateTime]
    ip_route_status_reason: NotRequired[str]
    description: NotRequired[str]
