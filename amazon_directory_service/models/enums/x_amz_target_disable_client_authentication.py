from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableClientAuthentication(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_CLIENT_AUTHENTICATION = "DirectoryService_20150416.DisableClientAuthentication"

    __str__ = str.__str__


XAmzTargetDisableClientAuthenticationOrStr: TypeAlias = Annotated[
    XAmzTargetDisableClientAuthentication | str, open_enum_validator(XAmzTargetDisableClientAuthentication)
]
