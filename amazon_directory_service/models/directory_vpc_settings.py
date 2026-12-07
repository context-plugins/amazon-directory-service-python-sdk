from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DirectoryVpcSettings(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The identifier of the VPC in which to create the directory."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The identifiers of the subnets for the directory servers. The two subnets must be in different Availability
    Zones. Directory Service creates a directory server and a DNS server in each of these subnets."""


class DirectoryVpcSettingsDict(TypedDict):
    vpc_id: str
    subnet_ids: list[str]
