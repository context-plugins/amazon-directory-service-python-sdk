from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HybridCustomerInstancesSettings(SdkBaseModel):
    customer_dns_ips: list[str] = Field(alias="CustomerDnsIps")
    """The IP addresses of the DNS servers or domain controllers in your self-managed AD environment."""

    instance_ids: list[str] = Field(alias="InstanceIds")
    """The identifiers of the self-managed instances with SSM used in hybrid directory."""


class HybridCustomerInstancesSettingsDict(TypedDict):
    customer_dns_ips: list[str]
    instance_ids: list[str]
