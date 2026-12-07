from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveIpRoutesRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier (ID) of the directory from which you want to remove the IP addresses."""

    cidr_ips: Optional[list[str]] = Field(default=UNSET, alias="CidrIps")
    """IP address blocks that you want to remove."""

    cidr_ipv6s: Optional[list[str]] = Field(default=UNSET, alias="CidrIpv6s")
    """IPv6 address blocks that you want to remove."""


class RemoveIpRoutesRequestDict(TypedDict):
    directory_id: str
    cidr_ips: NotRequired[list[str]]
    cidr_ipv6s: NotRequired[list[str]]
