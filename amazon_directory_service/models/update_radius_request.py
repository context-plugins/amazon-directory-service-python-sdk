from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .radius_settings import RadiusSettings, RadiusSettingsDict


class UpdateRadiusRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to update the RADIUS server information."""

    radius_settings: RadiusSettings = Field(alias="RadiusSettings")


class UpdateRadiusRequestDict(TypedDict):
    directory_id: str
    radius_settings: RadiusSettingsDict
