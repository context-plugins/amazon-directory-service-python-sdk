from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddIpRoutes(str, Enum):
    DIRECTORY_SERVICE_20150416_ADD_IP_ROUTES = "DirectoryService_20150416.AddIpRoutes"

    __str__ = str.__str__


XAmzTargetAddIpRoutesOrStr: TypeAlias = Annotated[
    XAmzTargetAddIpRoutes | str, open_enum_validator(XAmzTargetAddIpRoutes)
]
