from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HybridSettingsDescription(SdkBaseModel):
    self_managed_dns_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="SelfManagedDnsIpAddrs")
    """The IP addresses of the DNS servers in your self-managed AD environment."""

    self_managed_instance_ids: Optional[list[str]] = Field(default=UNSET, alias="SelfManagedInstanceIds")
    """The identifiers of the self-managed instances with SSM used for hybrid directory operations."""


class HybridSettingsDescriptionDict(TypedDict):
    self_managed_dns_ip_addrs: NotRequired[list[str]]
    self_managed_instance_ids: NotRequired[list[str]]
