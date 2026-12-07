from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.directory_size import DirectorySizeOrStr


class DirectorySizeUpdateSettings(SdkBaseModel):
    directory_size: Optional[DirectorySizeOrStr] = Field(default=UNSET, alias="DirectorySize")
    """The target directory size for the update operation."""


class DirectorySizeUpdateSettingsDict(TypedDict):
    directory_size: NotRequired[DirectorySizeOrStr]
