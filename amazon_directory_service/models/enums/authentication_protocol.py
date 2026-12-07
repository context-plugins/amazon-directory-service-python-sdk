from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationProtocol(str, Enum):
    """The protocol specified for your RADIUS endpoints."""

    PAP = "PAP"
    CHAP = "CHAP"
    MS_CHA_PV1 = "MS-CHAPv1"
    MS_CHA_PV2 = "MS-CHAPv2"

    __str__ = str.__str__


AuthenticationProtocolOrStr: TypeAlias = Annotated[
    AuthenticationProtocol | str, open_enum_validator(AuthenticationProtocol)
]
