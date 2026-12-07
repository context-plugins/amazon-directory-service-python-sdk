from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_vpc_settings import DirectoryVpcSettings, DirectoryVpcSettingsDict


class AssessmentConfiguration(SdkBaseModel):
    customer_dns_ips: list[str] = Field(alias="CustomerDnsIps")
    """A list of IP addresses for the DNS servers or domain controllers in your self-managed AD that are tested during
    the assessment."""

    dns_name: str = Field(alias="DnsName")
    """The fully qualified domain name (FQDN) of the self-managed AD domain to assess."""

    vpc_settings: DirectoryVpcSettings = Field(alias="VpcSettings")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The identifiers of the self-managed instances with SSM that are used to perform connectivity and validation
    tests."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """By default, the service attaches a security group to allow network access to the self-managed nodes in your
    Amazon VPC. You can optionally supply your own security group that allows network traffic to and from your
    self-managed domain controllers outside of your Amazon VPC."""


class AssessmentConfigurationDict(TypedDict):
    customer_dns_ips: list[str]
    dns_name: str
    vpc_settings: DirectoryVpcSettingsDict
    instance_ids: list[str]
    security_group_ids: NotRequired[list[str]]
