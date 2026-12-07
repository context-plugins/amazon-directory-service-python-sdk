from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_description import RegionDescription, RegionDescriptionDict


class DescribeRegionsResult(SdkBaseModel):
    regions_description: Optional[list[RegionDescription]] = Field(default=UNSET, alias="RegionsDescription")
    """List of Region information related to the directory for each replicated Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    DescribeRegions to retrieve the next set of items."""


class DescribeRegionsResultDict(TypedDict):
    regions_description: NotRequired[list[RegionDescriptionDict]]
    next_token: NotRequired[str]
