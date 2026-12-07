from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDescribeLdapsSettingsRequest(str, Enum):
    """The type of LDAP security to enable. Currently only the value Client is supported."""

    CLIENT = "Client"

    __str__ = str.__str__


TypeDescribeLdapsSettingsRequestOrStr: TypeAlias = Annotated[
    TypeDescribeLdapsSettingsRequest | str, open_enum_validator(TypeDescribeLdapsSettingsRequest)
]
