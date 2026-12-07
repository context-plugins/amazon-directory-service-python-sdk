from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SizeDirectoryDescription(str, Enum):
    """The directory size."""

    SMALL = "Small"
    LARGE = "Large"

    __str__ = str.__str__


SizeDirectoryDescriptionOrStr: TypeAlias = Annotated[
    SizeDirectoryDescription | str, open_enum_validator(SizeDirectoryDescription)
]
