from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberType(str, Enum):
    """The AD type of the member object."""

    USER = "USER"
    GROUP = "GROUP"
    COMPUTER = "COMPUTER"

    __str__ = str.__str__


MemberTypeOrStr: TypeAlias = Annotated[MemberType | str, open_enum_validator(MemberType)]
