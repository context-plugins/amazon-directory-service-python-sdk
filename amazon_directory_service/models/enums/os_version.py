from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsVersion(str, Enum):
    """The operating system (OS) version of the directory."""

    SERVER_2012 = "SERVER_2012"
    SERVER_2019 = "SERVER_2019"

    __str__ = str.__str__


OsVersionOrStr: TypeAlias = Annotated[OsVersion | str, open_enum_validator(OsVersion)]
