from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSettings(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_SETTINGS = "DirectoryService_20150416.UpdateSettings"

    __str__ = str.__str__


XAmzTargetUpdateSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSettings | str, open_enum_validator(XAmzTargetUpdateSettings)
]
