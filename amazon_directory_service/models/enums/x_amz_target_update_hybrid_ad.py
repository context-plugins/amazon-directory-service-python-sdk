from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateHybridAd(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_HYBRID_AD = "DirectoryService_20150416.UpdateHybridAD"

    __str__ = str.__str__


XAmzTargetUpdateHybridAdOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateHybridAd | str, open_enum_validator(XAmzTargetUpdateHybridAd)
]
