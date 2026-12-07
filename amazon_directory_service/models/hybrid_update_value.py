from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HybridUpdateValue(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The identifiers of the self-managed instances with SSM in the hybrid directory configuration."""

    dns_ips: Optional[list[str]] = Field(default=UNSET, alias="DnsIps")
    """The IP addresses of the DNS servers or domain controllers in the hybrid directory configuration."""


class HybridUpdateValueDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    dns_ips: NotRequired[list[str]]
