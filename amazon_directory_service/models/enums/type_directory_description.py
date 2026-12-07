from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDirectoryDescription(str, Enum):
    """The directory type."""

    SIMPLE_AD = "SimpleAD"
    AD_CONNECTOR = "ADConnector"
    MICROSOFT_AD = "MicrosoftAD"
    SHARED_MICROSOFT_AD = "SharedMicrosoftAD"

    __str__ = str.__str__


TypeDirectoryDescriptionOrStr: TypeAlias = Annotated[
    TypeDirectoryDescription | str, open_enum_validator(TypeDirectoryDescription)
]
