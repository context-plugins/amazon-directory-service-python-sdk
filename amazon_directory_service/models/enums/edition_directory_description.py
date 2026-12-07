from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EditionDirectoryDescription(str, Enum):
    """The edition associated with this directory."""

    ENTERPRISE = "Enterprise"
    STANDARD = "Standard"
    HYBRID = "Hybrid"

    __str__ = str.__str__


EditionDirectoryDescriptionOrStr: TypeAlias = Annotated[
    EditionDirectoryDescription | str, open_enum_validator(EditionDirectoryDescription)
]
