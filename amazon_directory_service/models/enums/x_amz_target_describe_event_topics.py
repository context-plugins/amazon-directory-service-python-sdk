from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventTopics(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_EVENT_TOPICS = "DirectoryService_20150416.DescribeEventTopics"

    __str__ = str.__str__


XAmzTargetDescribeEventTopicsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventTopics | str, open_enum_validator(XAmzTargetDescribeEventTopics)
]
