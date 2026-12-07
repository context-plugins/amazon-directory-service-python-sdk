from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSnapshot(str, Enum):
    """The snapshot type."""

    AUTO = "Auto"
    MANUAL = "Manual"

    __str__ = str.__str__


TypeSnapshotOrStr: TypeAlias = Annotated[TypeSnapshot | str, open_enum_validator(TypeSnapshot)]
