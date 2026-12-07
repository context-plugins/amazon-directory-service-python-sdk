from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonIamauth(str, Enum):
    """Reason the request was unauthorized."""

    IAM_AUTH = "IAM_AUTH"
    DIRECTORY_AUTH = "DIRECTORY_AUTH"
    DATA_DISABLED = "DATA_DISABLED"

    __str__ = str.__str__


ReasonIamauthOrStr: TypeAlias = Annotated[ReasonIamauth | str, open_enum_validator(ReasonIamauth)]
