from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateComputer(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_COMPUTER = "DirectoryService_20150416.CreateComputer"

    __str__ = str.__str__


XAmzTargetCreateComputerOrStr: TypeAlias = Annotated[
    XAmzTargetCreateComputer | str, open_enum_validator(XAmzTargetCreateComputer)
]
