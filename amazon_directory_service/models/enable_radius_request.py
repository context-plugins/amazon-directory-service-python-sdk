from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .radius_settings import RadiusSettings, RadiusSettingsDict


class EnableRadiusRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to enable MFA."""

    radius_settings: RadiusSettings = Field(alias="RadiusSettings")


class EnableRadiusRequestDict(TypedDict):
    directory_id: str
    radius_settings: RadiusSettingsDict
