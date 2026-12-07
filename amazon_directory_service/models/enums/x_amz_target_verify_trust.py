from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerifyTrust(str, Enum):
    DIRECTORY_SERVICE_20150416_VERIFY_TRUST = "DirectoryService_20150416.VerifyTrust"

    __str__ = str.__str__


XAmzTargetVerifyTrustOrStr: TypeAlias = Annotated[
    XAmzTargetVerifyTrust | str, open_enum_validator(XAmzTargetVerifyTrust)
]
