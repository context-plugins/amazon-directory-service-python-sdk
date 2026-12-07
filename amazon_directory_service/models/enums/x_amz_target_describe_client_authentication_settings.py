from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeClientAuthenticationSettings(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_CLIENT_AUTHENTICATION_SETTINGS = "DirectoryService_20150416.DescribeClientAuthenticationSettings"

    __str__ = str.__str__


XAmzTargetDescribeClientAuthenticationSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeClientAuthenticationSettings | str,
    open_enum_validator(XAmzTargetDescribeClientAuthenticationSettings),
]
