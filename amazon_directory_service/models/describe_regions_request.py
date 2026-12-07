from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeRegionsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region. For example, us-east-1."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeRegionsResult.NextToken value from a previous call to DescribeRegions. Pass null if this is the first
    call."""


class DescribeRegionsRequestDict(TypedDict):
    directory_id: str
    region_name: NotRequired[str]
    next_token: NotRequired[str]
