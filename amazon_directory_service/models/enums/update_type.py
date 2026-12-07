from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateType(str, Enum):
    """The type of updates you want to describe for the directory."""

    OS = "OS"
    NETWORK = "NETWORK"
    SIZE = "SIZE"

    __str__ = str.__str__


UpdateTypeOrStr: TypeAlias = Annotated[UpdateType | str, open_enum_validator(UpdateType)]
