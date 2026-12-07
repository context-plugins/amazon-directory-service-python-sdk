from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSettings(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_SETTINGS = "DirectoryService_20150416.DescribeSettings"

    __str__ = str.__str__


XAmzTargetDescribeSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSettings | str, open_enum_validator(XAmzTargetDescribeSettings)
]
