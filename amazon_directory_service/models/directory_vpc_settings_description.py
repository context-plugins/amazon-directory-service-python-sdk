from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryVpcSettingsDescription(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the VPC that the directory is in."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The identifiers of the subnets for the directory servers."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The domain controller security group identifier for the directory."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The list of Availability Zones that the directory is in."""


class DirectoryVpcSettingsDescriptionDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_id: NotRequired[str]
    availability_zones: NotRequired[list[str]]
