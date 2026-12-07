from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableDirectoryDataAccess(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_DIRECTORY_DATA_ACCESS = "DirectoryService_20150416.EnableDirectoryDataAccess"

    __str__ = str.__str__


XAmzTargetEnableDirectoryDataAccessOrStr: TypeAlias = Annotated[
    XAmzTargetEnableDirectoryDataAccess | str, open_enum_validator(XAmzTargetEnableDirectoryDataAccess)
]
