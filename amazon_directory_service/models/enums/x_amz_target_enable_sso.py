from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableSso(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_SSO = "DirectoryService_20150416.EnableSso"

    __str__ = str.__str__


XAmzTargetEnableSsoOrStr: TypeAlias = Annotated[XAmzTargetEnableSso | str, open_enum_validator(XAmzTargetEnableSso)]
