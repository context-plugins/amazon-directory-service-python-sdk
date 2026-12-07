from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupScopeGroup(str, Enum):
    """The scope of the AD group. For details, see Active Directory security groups"""

    DOMAIN_LOCAL = "DomainLocal"
    GLOBAL = "Global"
    UNIVERSAL = "Universal"
    BUILTIN_LOCAL = "BuiltinLocal"

    __str__ = str.__str__


GroupScopeGroupOrStr: TypeAlias = Annotated[GroupScopeGroup | str, open_enum_validator(GroupScopeGroup)]
