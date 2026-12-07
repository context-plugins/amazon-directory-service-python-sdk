from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.os_version_os_update_settings import OsVersionOsUpdateSettingsOrStr


class OsUpdateSettings(SdkBaseModel):
    os_version: Optional[OsVersionOsUpdateSettingsOrStr] = Field(default=UNSET, alias="OSVersion")
    """OS version that the directory needs to be updated to."""


class OsUpdateSettingsDict(TypedDict):
    os_version: NotRequired[OsVersionOsUpdateSettingsOrStr]
