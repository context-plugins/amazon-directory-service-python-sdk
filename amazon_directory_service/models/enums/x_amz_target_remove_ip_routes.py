from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveIpRoutes(str, Enum):
    DIRECTORY_SERVICE_20150416_REMOVE_IP_ROUTES = "DirectoryService_20150416.RemoveIpRoutes"

    __str__ = str.__str__


XAmzTargetRemoveIpRoutesOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveIpRoutes | str, open_enum_validator(XAmzTargetRemoveIpRoutes)
]
