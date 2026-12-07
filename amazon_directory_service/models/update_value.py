from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .os_update_settings import OsUpdateSettings, OsUpdateSettingsDict


class UpdateValue(SdkBaseModel):
    os_update_settings: Optional[OsUpdateSettings] = Field(default=UNSET, alias="OSUpdateSettings")


class UpdateValueDict(TypedDict):
    os_update_settings: NotRequired[OsUpdateSettingsDict]
