from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionType(str, Enum):
    """Specifies whether the Region is the primary Region or an additional Region."""

    PRIMARY = "Primary"
    ADDITIONAL = "Additional"

    __str__ = str.__str__


RegionTypeOrStr: TypeAlias = Annotated[RegionType | str, open_enum_validator(RegionType)]
