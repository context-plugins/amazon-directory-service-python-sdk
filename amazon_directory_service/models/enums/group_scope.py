from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupScope(str, Enum):
    """The scope of the AD group. For details, see Active Directory security groups."""

    DOMAIN_LOCAL = "DomainLocal"
    GLOBAL = "Global"
    UNIVERSAL = "Universal"
    BUILTIN_LOCAL = "BuiltinLocal"

    __str__ = str.__str__


GroupScopeOrStr: TypeAlias = Annotated[GroupScope | str, open_enum_validator(GroupScope)]
