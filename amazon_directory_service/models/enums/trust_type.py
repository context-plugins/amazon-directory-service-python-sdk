from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustType(str, Enum):
    """The trust relationship type. Forest is the default."""

    FOREST = "Forest"
    EXTERNAL = "External"

    __str__ = str.__str__


TrustTypeOrStr: TypeAlias = Annotated[TrustType | str, open_enum_validator(TrustType)]
