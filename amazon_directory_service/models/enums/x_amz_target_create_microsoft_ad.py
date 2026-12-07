from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateMicrosoftAd(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_MICROSOFT_AD = "DirectoryService_20150416.CreateMicrosoftAD"

    __str__ = str.__str__


XAmzTargetCreateMicrosoftAdOrStr: TypeAlias = Annotated[
    XAmzTargetCreateMicrosoftAd | str, open_enum_validator(XAmzTargetCreateMicrosoftAd)
]
