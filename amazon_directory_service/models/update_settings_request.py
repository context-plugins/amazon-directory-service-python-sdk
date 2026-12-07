from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .setting import Setting, SettingDict


class UpdateSettingsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to update settings."""

    settings: list[Setting] = Field(alias="Settings")
    """The list of Setting objects."""


class UpdateSettingsRequestDict(TypedDict):
    directory_id: str
    settings: list[SettingDict]
