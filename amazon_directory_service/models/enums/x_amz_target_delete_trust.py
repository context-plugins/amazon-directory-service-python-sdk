from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTrust(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_TRUST = "DirectoryService_20150416.DeleteTrust"

    __str__ = str.__str__


XAmzTargetDeleteTrustOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTrust | str, open_enum_validator(XAmzTargetDeleteTrust)
]
