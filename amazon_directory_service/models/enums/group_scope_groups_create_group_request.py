from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupScopeGroupsCreateGroupRequest(str, Enum):
    """The scope of the AD group. For details, see Active Directory security group scope."""

    DOMAIN_LOCAL = "DomainLocal"
    GLOBAL = "Global"
    UNIVERSAL = "Universal"
    BUILTIN_LOCAL = "BuiltinLocal"

    __str__ = str.__str__


GroupScopeGroupsCreateGroupRequestOrStr: TypeAlias = Annotated[
    GroupScopeGroupsCreateGroupRequest | str, open_enum_validator(GroupScopeGroupsCreateGroupRequest)
]
