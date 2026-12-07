from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """Reason the request failed for the specified directory."""

    INVALID_DIRECTORY_STATE = "INVALID_DIRECTORY_STATE"
    DIRECTORY_TIMEOUT = "DIRECTORY_TIMEOUT"
    DIRECTORY_RESOURCES_EXCEEDED = "DIRECTORY_RESOURCES_EXCEEDED"
    NO_DISK_SPACE = "NO_DISK_SPACE"
    TRUST_AUTH_FAILURE = "TRUST_AUTH_FAILURE"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
