from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableSso(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_SSO = "DirectoryService_20150416.DisableSso"

    __str__ = str.__str__


XAmzTargetDisableSsoOrStr: TypeAlias = Annotated[XAmzTargetDisableSso | str, open_enum_validator(XAmzTargetDisableSso)]
