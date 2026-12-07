from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unshare_target import UnshareTarget, UnshareTargetDict


class UnshareDirectoryRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the Managed Microsoft AD directory that you want to stop sharing."""

    unshare_target: UnshareTarget = Field(alias="UnshareTarget")


class UnshareDirectoryRequestDict(TypedDict):
    directory_id: str
    unshare_target: UnshareTargetDict
