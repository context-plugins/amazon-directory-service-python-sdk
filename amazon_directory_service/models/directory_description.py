from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .directory_connect_settings_description import (
    DirectoryConnectSettingsDescription,
    DirectoryConnectSettingsDescriptionDict,
)
from .directory_vpc_settings_description import DirectoryVpcSettingsDescription, DirectoryVpcSettingsDescriptionDict
from .enums.edition_directory_description import EditionDirectoryDescriptionOrStr
from .enums.network_type_directory_description import NetworkTypeDirectoryDescriptionOrStr
from .enums.os_version import OsVersionOrStr
from .enums.radius_status import RadiusStatusOrStr
from .enums.share_method import ShareMethodOrStr
from .enums.share_status import ShareStatusOrStr
from .enums.size_directory_description import SizeDirectoryDescriptionOrStr
from .enums.stage import StageOrStr
from .enums.type_directory_description import TypeDirectoryDescriptionOrStr
from .hybrid_settings_description import HybridSettingsDescription, HybridSettingsDescriptionDict
from .owner_directory_description import OwnerDirectoryDescription, OwnerDirectoryDescriptionDict
from .radius_settings import RadiusSettings, RadiusSettingsDict
from .regions_info import RegionsInfo, RegionsInfoDict


class DirectoryDescription(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The directory identifier."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The fully qualified name of the directory."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """The short name of the directory."""

    size: Optional[SizeDirectoryDescriptionOrStr] = Field(default=UNSET, alias="Size")
    """The directory size."""

    edition: Optional[EditionDirectoryDescriptionOrStr] = Field(default=UNSET, alias="Edition")
    """The edition associated with this directory."""

    alias: Optional[str] = Field(default=UNSET, alias="Alias")
    """The alias for the directory. If no alias exists, the alias is the directory identifier, such as d-XXXXXXXXXX."""

    access_url: Optional[str] = Field(default=UNSET, alias="AccessUrl")
    """The access URL for the directory, such as http://.awsapps.com. If no alias exists, is the directory identifier,
    such as d-XXXXXXXXXX."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the directory."""

    dns_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddrs")
    """The IP addresses of the DNS servers for the directory. For a Simple AD or Microsoft AD directory, these are the
    IP addresses of the Simple AD or Microsoft AD directory servers. For an AD Connector directory, these are the IP
    addresses of self-managed directory to which the AD Connector is connected."""

    dns_ipv6_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpv6Addrs")
    """The IPv6 addresses of the DNS servers for the directory. For a Simple AD or Microsoft AD directory, these are the
    IPv6 addresses of the Simple AD or Microsoft AD directory servers. For an AD Connector directory, these are the IPv6
    addresses of the DNS servers or domain controllers in your self-managed directory to which the AD Connector is
    connected."""

    stage: Optional[StageOrStr] = Field(default=UNSET, alias="Stage")
    """The current stage of the directory."""

    share_status: Optional[ShareStatusOrStr] = Field(default=UNSET, alias="ShareStatus")
    """Current directory status of the shared Managed Microsoft AD directory."""

    share_method: Optional[ShareMethodOrStr] = Field(default=UNSET, alias="ShareMethod")
    """The method used when sharing a directory to determine whether the directory should be shared within your Amazon
    Web Services organization (ORGANIZATIONS) or with any Amazon Web Services account by sending a shared directory
    request (HANDSHAKE)."""

    share_notes: Optional[str] = Field(default=UNSET, alias="ShareNotes")
    """A directory share request that is sent by the directory owner to the directory consumer. The request includes a
    typed message to help the directory consumer administrator determine whether to approve or reject the share
    invitation."""

    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """The date and time when the directory was created."""

    stage_last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StageLastUpdatedDateTime")
    """The date and time when the stage was last updated."""

    type_: Optional[TypeDirectoryDescriptionOrStr] = Field(default=UNSET, alias="Type")
    """The directory type."""

    vpc_settings: Optional[DirectoryVpcSettingsDescription] = Field(default=UNSET, alias="VpcSettings")
    connect_settings: Optional[DirectoryConnectSettingsDescription] = Field(default=UNSET, alias="ConnectSettings")
    radius_settings: Optional[RadiusSettings] = Field(default=UNSET, alias="RadiusSettings")
    radius_status: Optional[RadiusStatusOrStr] = Field(default=UNSET, alias="RadiusStatus")
    """The status of the RADIUS MFA server connection."""

    stage_reason: Optional[str] = Field(default=UNSET, alias="StageReason")
    """Additional information about the directory stage."""

    sso_enabled: Optional[bool] = Field(default=UNSET, alias="SsoEnabled")
    """Indicates whether single sign-on is enabled for the directory. For more information, see EnableSso and
    DisableSso."""

    desired_number_of_domain_controllers: Optional[int] = Field(default=UNSET, alias="DesiredNumberOfDomainControllers")
    """The desired number of domain controllers in the directory if the directory is Microsoft AD."""

    owner_directory_description: Optional[OwnerDirectoryDescription] = Field(
        default=UNSET, alias="OwnerDirectoryDescription"
    )
    regions_info: Optional[RegionsInfo] = Field(default=UNSET, alias="RegionsInfo")
    os_version: Optional[OsVersionOrStr] = Field(default=UNSET, alias="OsVersion")
    """The operating system (OS) version of the directory."""

    hybrid_settings: Optional[HybridSettingsDescription] = Field(default=UNSET, alias="HybridSettings")
    network_type: Optional[NetworkTypeDirectoryDescriptionOrStr] = Field(default=UNSET, alias="NetworkType")
    """The network type of the directory."""


class DirectoryDescriptionDict(TypedDict):
    directory_id: NotRequired[str]
    name: NotRequired[str]
    short_name: NotRequired[str]
    size: NotRequired[SizeDirectoryDescriptionOrStr]
    edition: NotRequired[EditionDirectoryDescriptionOrStr]
    alias: NotRequired[str]
    access_url: NotRequired[str]
    description: NotRequired[str]
    dns_ip_addrs: NotRequired[list[str]]
    dns_ipv6_addrs: NotRequired[list[str]]
    stage: NotRequired[StageOrStr]
    share_status: NotRequired[ShareStatusOrStr]
    share_method: NotRequired[ShareMethodOrStr]
    share_notes: NotRequired[str]
    launch_time: NotRequired[RFC3339DateTime]
    stage_last_updated_date_time: NotRequired[RFC3339DateTime]
    type_: NotRequired[TypeDirectoryDescriptionOrStr]
    vpc_settings: NotRequired[DirectoryVpcSettingsDescriptionDict]
    connect_settings: NotRequired[DirectoryConnectSettingsDescriptionDict]
    radius_settings: NotRequired[RadiusSettingsDict]
    radius_status: NotRequired[RadiusStatusOrStr]
    stage_reason: NotRequired[str]
    sso_enabled: NotRequired[bool]
    desired_number_of_domain_controllers: NotRequired[int]
    owner_directory_description: NotRequired[OwnerDirectoryDescriptionDict]
    regions_info: NotRequired[RegionsInfoDict]
    os_version: NotRequired[OsVersionOrStr]
    hybrid_settings: NotRequired[HybridSettingsDescriptionDict]
    network_type: NotRequired[NetworkTypeDirectoryDescriptionOrStr]
