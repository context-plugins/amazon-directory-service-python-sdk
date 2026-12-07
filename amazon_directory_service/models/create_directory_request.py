from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_vpc_settings import DirectoryVpcSettings, DirectoryVpcSettingsDict
from .enums.network_type_create_directory_request import NetworkTypeCreateDirectoryRequestOrStr
from .enums.size import SizeOrStr
from .tag_model import TagModel, TagModelDict


class CreateDirectoryRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The fully qualified name for the directory, such as corp.example.com."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """The NetBIOS name of the directory, such as CORP."""

    password: str = Field(alias="Password")
    r"""The password for the directory administrator. The directory creation process creates a directory administrator
    account with the user name Administrator and this password. If you need to change the password for the administrator
    account, you can use the ResetUserPassword API call. The regex pattern for this string is made up of the following
    conditions: Length (?=^.{8,64}$) – Must be between 8 and 64 characters AND any 3 of the following password
    complexity rules required by Active Directory: Numbers and upper case and lowercase (?=.*\d)(?=.*[A-Z])(?=.*[a-z])
    Numbers and special characters and"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the directory."""

    size: SizeOrStr = Field(alias="Size")
    """The size of the directory."""

    vpc_settings: Optional[DirectoryVpcSettings] = Field(default=UNSET, alias="VpcSettings")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the Simple AD directory."""

    network_type: Optional[NetworkTypeCreateDirectoryRequestOrStr] = Field(default=UNSET, alias="NetworkType")
    """The network type for your directory. Simple AD supports IPv4 and Dual-stack only."""


class CreateDirectoryRequestDict(TypedDict):
    name: str
    short_name: NotRequired[str]
    password: str
    description: NotRequired[str]
    size: SizeOrStr
    vpc_settings: NotRequired[DirectoryVpcSettingsDict]
    tags: NotRequired[list[TagModelDict]]
    network_type: NotRequired[NetworkTypeCreateDirectoryRequestOrStr]
