from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsVersionOsUpdateSettings(str, Enum):
    """OS version that the directory needs to be updated to."""

    SERVER_2012 = "SERVER_2012"
    SERVER_2019 = "SERVER_2019"

    __str__ = str.__str__


OsVersionOsUpdateSettingsOrStr: TypeAlias = Annotated[
    OsVersionOsUpdateSettings | str, open_enum_validator(OsVersionOsUpdateSettings)
]
