from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_connect_settings import DirectoryConnectSettings, DirectoryConnectSettingsDict
from .enums.network_type import NetworkTypeOrStr
from .enums.size import SizeOrStr
from .tag_model import TagModel, TagModelDict


class ConnectDirectoryRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The fully qualified name of your self-managed directory, such as corp.example.com."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """The NetBIOS name of your self-managed directory, such as CORP."""

    password: str = Field(alias="Password")
    """The password for your self-managed user account."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the directory."""

    size: SizeOrStr = Field(alias="Size")
    """The size of the directory."""

    connect_settings: DirectoryConnectSettings = Field(alias="ConnectSettings")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to AD Connector."""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="NetworkType")
    """The network type for your directory. The default value is IPv4 or IPv6 based on the provided subnet
    capabilities."""


class ConnectDirectoryRequestDict(TypedDict):
    name: str
    short_name: NotRequired[str]
    password: str
    description: NotRequired[str]
    size: SizeOrStr
    connect_settings: DirectoryConnectSettingsDict
    tags: NotRequired[list[TagModelDict]]
    network_type: NotRequired[NetworkTypeOrStr]
