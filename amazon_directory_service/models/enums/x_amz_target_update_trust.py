from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTrust(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_TRUST = "DirectoryService_20150416.UpdateTrust"

    __str__ = str.__str__


XAmzTargetUpdateTrustOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTrust | str, open_enum_validator(XAmzTargetUpdateTrust)
]
