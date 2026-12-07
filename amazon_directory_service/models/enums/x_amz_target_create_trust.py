from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTrust(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_TRUST = "DirectoryService_20150416.CreateTrust"

    __str__ = str.__str__


XAmzTargetCreateTrustOrStr: TypeAlias = Annotated[
    XAmzTargetCreateTrust | str, open_enum_validator(XAmzTargetCreateTrust)
]
