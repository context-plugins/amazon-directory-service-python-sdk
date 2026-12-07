from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .directory_vpc_settings import DirectoryVpcSettings, DirectoryVpcSettingsDict
from .enums.region_type import RegionTypeOrStr
from .enums.status_region_description import StatusRegionDescriptionOrStr


class RegionDescription(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region. For example, us-east-1."""

    region_type: Optional[RegionTypeOrStr] = Field(default=UNSET, alias="RegionType")
    """Specifies whether the Region is the primary Region or an additional Region."""

    status: Optional[StatusRegionDescriptionOrStr] = Field(default=UNSET, alias="Status")
    """The status of the replication process for the specified Region."""

    vpc_settings: Optional[DirectoryVpcSettings] = Field(default=UNSET, alias="VpcSettings")
    desired_number_of_domain_controllers: Optional[int] = Field(default=UNSET, alias="DesiredNumberOfDomainControllers")
    """The desired number of domain controllers in the specified Region for the specified directory."""

    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """Specifies when the Region replication began."""

    status_last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusLastUpdatedDateTime")
    """The date and time that the Region status was last updated."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time that the Region description was last updated."""


class RegionDescriptionDict(TypedDict):
    directory_id: NotRequired[str]
    region_name: NotRequired[str]
    region_type: NotRequired[RegionTypeOrStr]
    status: NotRequired[StatusRegionDescriptionOrStr]
    vpc_settings: NotRequired[DirectoryVpcSettingsDict]
    desired_number_of_domain_controllers: NotRequired[int]
    launch_time: NotRequired[RFC3339DateTime]
    status_last_updated_date_time: NotRequired[RFC3339DateTime]
    last_updated_date_time: NotRequired[RFC3339DateTime]
