from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterEventTopic(str, Enum):
    DIRECTORY_SERVICE_20150416_REGISTER_EVENT_TOPIC = "DirectoryService_20150416.RegisterEventTopic"

    __str__ = str.__str__


XAmzTargetRegisterEventTopicOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterEventTopic | str, open_enum_validator(XAmzTargetRegisterEventTopic)
]
