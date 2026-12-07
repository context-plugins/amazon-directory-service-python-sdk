from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIpRoutes(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_IP_ROUTES = "DirectoryService_20150416.ListIpRoutes"

    __str__ = str.__str__


XAmzTargetListIpRoutesOrStr: TypeAlias = Annotated[
    XAmzTargetListIpRoutes | str, open_enum_validator(XAmzTargetListIpRoutes)
]
