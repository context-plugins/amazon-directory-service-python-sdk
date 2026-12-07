from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_type_network_update_settings import NetworkTypeNetworkUpdateSettingsOrStr


class NetworkUpdateSettings(SdkBaseModel):
    network_type: Optional[NetworkTypeNetworkUpdateSettingsOrStr] = Field(default=UNSET, alias="NetworkType")
    """The target network type for the directory update."""

    customer_dns_ips_v6: Optional[list[str]] = Field(default=UNSET, alias="CustomerDnsIpsV6")
    """IPv6 addresses of DNS servers or domain controllers in the self-managed directory. Required only when updating an
    AD Connector directory."""


class NetworkUpdateSettingsDict(TypedDict):
    network_type: NotRequired[NetworkTypeNetworkUpdateSettingsOrStr]
    customer_dns_ips_v6: NotRequired[list[str]]
