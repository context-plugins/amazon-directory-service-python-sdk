from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateTypeUpdateDirectorySetupRequest(str, Enum):
    """The type of update to perform on the directory."""

    OS = "OS"
    NETWORK = "NETWORK"
    SIZE = "SIZE"

    __str__ = str.__str__


UpdateTypeUpdateDirectorySetupRequestOrStr: TypeAlias = Annotated[
    UpdateTypeUpdateDirectorySetupRequest | str, open_enum_validator(UpdateTypeUpdateDirectorySetupRequest)
]
