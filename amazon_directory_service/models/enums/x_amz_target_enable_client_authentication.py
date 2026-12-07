from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableClientAuthentication(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_CLIENT_AUTHENTICATION = "DirectoryService_20150416.EnableClientAuthentication"

    __str__ = str.__str__


XAmzTargetEnableClientAuthenticationOrStr: TypeAlias = Annotated[
    XAmzTargetEnableClientAuthentication | str, open_enum_validator(XAmzTargetEnableClientAuthentication)
]
