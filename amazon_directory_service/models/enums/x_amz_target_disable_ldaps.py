from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableLdaps(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_LDAPS = "DirectoryService_20150416.DisableLDAPS"

    __str__ = str.__str__


XAmzTargetDisableLdapsOrStr: TypeAlias = Annotated[
    XAmzTargetDisableLdaps | str, open_enum_validator(XAmzTargetDisableLdaps)
]
