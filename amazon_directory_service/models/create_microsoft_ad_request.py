from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_vpc_settings import DirectoryVpcSettings, DirectoryVpcSettingsDict
from .enums.edition import EditionOrStr
from .enums.network_type_create_microsoft_ad_request import NetworkTypeCreateMicrosoftAdRequestOrStr
from .tag_model import TagModel, TagModelDict


class CreateMicrosoftAdRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The fully qualified domain name for the Managed Microsoft AD directory, such as corp.example.com. This name will
    resolve inside your VPC only. It does not need to be publicly resolvable."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """The NetBIOS name for your domain, such as CORP. If you don't specify a NetBIOS name, it will default to the first
    part of your directory DNS. For example, CORP for the directory DNS corp.example.com."""

    password: str = Field(alias="Password")
    """The password for the default administrative user named Admin. If you need to change the password for the
    administrator account, you can use the ResetUserPassword API call."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the directory. This label will appear on the Amazon Web Services console Directory Details page
    after the directory is created."""

    vpc_settings: DirectoryVpcSettings = Field(alias="VpcSettings")
    edition: Optional[EditionOrStr] = Field(default=UNSET, alias="Edition")
    """Managed Microsoft AD is available in two editions: Standard and Enterprise. Enterprise is the default."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the Managed Microsoft AD directory."""

    network_type: Optional[NetworkTypeCreateMicrosoftAdRequestOrStr] = Field(default=UNSET, alias="NetworkType")
    """The network type for your domain. The default value is IPv4 or IPv6 based on the provided subnet capabilities."""


class CreateMicrosoftAdRequestDict(TypedDict):
    name: str
    short_name: NotRequired[str]
    password: str
    description: NotRequired[str]
    vpc_settings: DirectoryVpcSettingsDict
    edition: NotRequired[EditionOrStr]
    tags: NotRequired[list[TagModelDict]]
    network_type: NotRequired[NetworkTypeCreateMicrosoftAdRequestOrStr]
