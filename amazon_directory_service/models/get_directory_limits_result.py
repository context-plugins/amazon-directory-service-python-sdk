from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_limits import DirectoryLimits, DirectoryLimitsDict


class GetDirectoryLimitsResult(SdkBaseModel):
    directory_limits: Optional[DirectoryLimits] = Field(default=UNSET, alias="DirectoryLimits")


class GetDirectoryLimitsResultDict(TypedDict):
    directory_limits: NotRequired[DirectoryLimitsDict]
