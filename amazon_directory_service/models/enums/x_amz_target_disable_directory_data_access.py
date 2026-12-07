from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableDirectoryDataAccess(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_DIRECTORY_DATA_ACCESS = "DirectoryService_20150416.DisableDirectoryDataAccess"

    __str__ = str.__str__


XAmzTargetDisableDirectoryDataAccessOrStr: TypeAlias = Annotated[
    XAmzTargetDisableDirectoryDataAccess | str, open_enum_validator(XAmzTargetDisableDirectoryDataAccess)
]
