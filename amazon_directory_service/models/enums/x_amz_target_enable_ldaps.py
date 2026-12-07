from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableLdaps(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_LDAPS = "DirectoryService_20150416.EnableLDAPS"

    __str__ = str.__str__


XAmzTargetEnableLdapsOrStr: TypeAlias = Annotated[
    XAmzTargetEnableLdaps | str, open_enum_validator(XAmzTargetEnableLdaps)
]
