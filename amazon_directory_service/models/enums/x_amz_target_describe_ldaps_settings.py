from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLdapsSettings(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_LDAPS_SETTINGS = "DirectoryService_20150416.DescribeLDAPSSettings"

    __str__ = str.__str__


XAmzTargetDescribeLdapsSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLdapsSettings | str, open_enum_validator(XAmzTargetDescribeLdapsSettings)
]
