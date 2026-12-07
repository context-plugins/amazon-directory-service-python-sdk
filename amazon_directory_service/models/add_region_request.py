from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .directory_vpc_settings import DirectoryVpcSettings, DirectoryVpcSettingsDict


class AddRegionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory to which you want to add Region replication."""

    region_name: str = Field(alias="RegionName")
    """The name of the Region where you want to add domain controllers for replication. For example, us-east-1."""

    vpc_settings: DirectoryVpcSettings = Field(alias="VPCSettings")


class AddRegionRequestDict(TypedDict):
    directory_id: str
    region_name: str
    vpc_settings: DirectoryVpcSettingsDict
