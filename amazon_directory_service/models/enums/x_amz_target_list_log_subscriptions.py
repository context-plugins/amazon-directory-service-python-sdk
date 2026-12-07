from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogSubscriptions(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_LOG_SUBSCRIPTIONS = "DirectoryService_20150416.ListLogSubscriptions"

    __str__ = str.__str__


XAmzTargetListLogSubscriptionsOrStr: TypeAlias = Annotated[
    XAmzTargetListLogSubscriptions | str, open_enum_validator(XAmzTargetListLogSubscriptions)
]
