from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectorySize(str, Enum):
    """The target directory size for the update operation."""

    SMALL = "Small"
    LARGE = "Large"

    __str__ = str.__str__


DirectorySizeOrStr: TypeAlias = Annotated[DirectorySize | str, open_enum_validator(DirectorySize)]
