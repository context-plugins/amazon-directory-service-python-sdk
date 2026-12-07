from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionsInfo(SdkBaseModel):
    primary_region: Optional[str] = Field(default=UNSET, alias="PrimaryRegion")
    """The Region where the Managed Microsoft AD directory was originally created."""

    additional_regions: Optional[list[str]] = Field(default=UNSET, alias="AdditionalRegions")
    """Lists the Regions where the directory has been replicated, excluding the primary Region."""


class RegionsInfoDict(TypedDict):
    primary_region: NotRequired[str]
    additional_regions: NotRequired[list[str]]
