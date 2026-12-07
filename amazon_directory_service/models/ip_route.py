from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpRoute(SdkBaseModel):
    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """IP address block in CIDR format, such as 10.0.0.0/24. This is often the address block of the DNS server used for
    your self-managed domain. For a single IP address, use a CIDR address block with /32. For example, 10.0.0.0/32."""

    cidr_ipv6: Optional[str] = Field(default=UNSET, alias="CidrIpv6")
    """IPv6 address block in CIDR format, such as 2001:db8::/32. This is often the address block of the DNS server used
    for your self-managed domain. For a single IPv6 address, use a CIDR address block with /128. For example,
    2001:db8::1/128."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the address block."""


class IpRouteDict(TypedDict):
    cidr_ip: NotRequired[str]
    cidr_ipv6: NotRequired[str]
    description: NotRequired[str]
