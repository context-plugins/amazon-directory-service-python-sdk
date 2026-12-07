from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLogSubscription(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_LOG_SUBSCRIPTION = "DirectoryService_20150416.DeleteLogSubscription"

    __str__ = str.__str__


XAmzTargetDeleteLogSubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLogSubscription | str, open_enum_validator(XAmzTargetDeleteLogSubscription)
]
