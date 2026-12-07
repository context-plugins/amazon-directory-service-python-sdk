from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_vpc_settings_description import DirectoryVpcSettingsDescription, DirectoryVpcSettingsDescriptionDict
from .enums.network_type_owner_directory_description import NetworkTypeOwnerDirectoryDescriptionOrStr
from .enums.radius_status_owner_directory_description import RadiusStatusOwnerDirectoryDescriptionOrStr
from .radius_settings import RadiusSettings, RadiusSettingsDict


class OwnerDirectoryDescription(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """Identifier of the Managed Microsoft AD directory in the directory owner account."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """Identifier of the directory owner account."""

    dns_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddrs")
    """IP address of the directory’s domain controllers."""

    dns_ipv6_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpv6Addrs")
    """IPv6 addresses of the directory’s domain controllers."""

    vpc_settings: Optional[DirectoryVpcSettingsDescription] = Field(default=UNSET, alias="VpcSettings")
    radius_settings: Optional[RadiusSettings] = Field(default=UNSET, alias="RadiusSettings")
    radius_status: Optional[RadiusStatusOwnerDirectoryDescriptionOrStr] = Field(default=UNSET, alias="RadiusStatus")
    """The status of the RADIUS server."""

    network_type: Optional[NetworkTypeOwnerDirectoryDescriptionOrStr] = Field(default=UNSET, alias="NetworkType")
    """Network type of the directory in the directory owner account."""


class OwnerDirectoryDescriptionDict(TypedDict):
    directory_id: NotRequired[str]
    account_id: NotRequired[str]
    dns_ip_addrs: NotRequired[list[str]]
    dns_ipv6_addrs: NotRequired[list[str]]
    vpc_settings: NotRequired[DirectoryVpcSettingsDescriptionDict]
    radius_settings: NotRequired[RadiusSettingsDict]
    radius_status: NotRequired[RadiusStatusOwnerDirectoryDescriptionOrStr]
    network_type: NotRequired[NetworkTypeOwnerDirectoryDescriptionOrStr]
