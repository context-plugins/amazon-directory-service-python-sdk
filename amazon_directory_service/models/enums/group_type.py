from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupType(str, Enum):
    """The AD group type. For details, see Active Directory security group type."""

    DISTRIBUTION = "Distribution"
    SECURITY = "Security"

    __str__ = str.__str__


GroupTypeOrStr: TypeAlias = Annotated[GroupType | str, open_enum_validator(GroupType)]
