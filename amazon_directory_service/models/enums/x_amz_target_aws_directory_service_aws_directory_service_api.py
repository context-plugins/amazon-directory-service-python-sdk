from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi(str, Enum):
    DIRECTORY_SERVICE_20150416_ACCEPT_SHARED_DIRECTORY = "DirectoryService_20150416.AcceptSharedDirectory"

    __str__ = str.__str__


XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi | str,
    open_enum_validator(XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi),
]
