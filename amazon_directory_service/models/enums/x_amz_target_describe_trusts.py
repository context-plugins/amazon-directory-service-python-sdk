from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTrusts(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_TRUSTS = "DirectoryService_20150416.DescribeTrusts"

    __str__ = str.__str__


XAmzTargetDescribeTrustsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTrusts | str, open_enum_validator(XAmzTargetDescribeTrusts)
]
