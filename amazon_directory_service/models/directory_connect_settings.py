from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryConnectSettings(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The identifier of the VPC in which the AD Connector is created."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet identifiers in the VPC in which the AD Connector is created."""

    customer_dns_ips: Optional[list[str]] = Field(default=UNSET, alias="CustomerDnsIps")
    """The IP addresses of DNS servers or domain controllers in your self-managed directory."""

    customer_dns_ips_v6: Optional[list[str]] = Field(default=UNSET, alias="CustomerDnsIpsV6")
    """The IPv6 addresses of DNS servers or domain controllers in your self-managed directory."""

    customer_user_name: str = Field(alias="CustomerUserName")
    """The user name of an account in your self-managed directory that is used to connect to the directory. This account
    must have the following permissions: Read users and groups Create computer objects Join computers to the domain"""


class DirectoryConnectSettingsDict(TypedDict):
    vpc_id: str
    subnet_ids: list[str]
    customer_dns_ips: NotRequired[list[str]]
    customer_dns_ips_v6: NotRequired[list[str]]
    customer_user_name: str
