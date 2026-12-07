from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResetUserPassword(str, Enum):
    DIRECTORY_SERVICE_20150416_RESET_USER_PASSWORD = "DirectoryService_20150416.ResetUserPassword"

    __str__ = str.__str__


XAmzTargetResetUserPasswordOrStr: TypeAlias = Annotated[
    XAmzTargetResetUserPassword | str, open_enum_validator(XAmzTargetResetUserPassword)
]
