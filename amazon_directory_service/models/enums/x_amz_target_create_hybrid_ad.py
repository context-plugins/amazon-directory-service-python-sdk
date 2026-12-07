from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateHybridAd(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_HYBRID_AD = "DirectoryService_20150416.CreateHybridAD"

    __str__ = str.__str__


XAmzTargetCreateHybridAdOrStr: TypeAlias = Annotated[
    XAmzTargetCreateHybridAd | str, open_enum_validator(XAmzTargetCreateHybridAd)
]
