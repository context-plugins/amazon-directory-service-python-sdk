from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Edition(str, Enum):
    """Managed Microsoft AD is available in two editions: Standard and Enterprise. Enterprise is the default."""

    ENTERPRISE = "Enterprise"
    STANDARD = "Standard"
    HYBRID = "Hybrid"

    __str__ = str.__str__


EditionOrStr: TypeAlias = Annotated[Edition | str, open_enum_validator(Edition)]
