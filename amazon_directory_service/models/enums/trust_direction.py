from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustDirection(str, Enum):
    """The direction of the trust relationship."""

    ONE_WAY_OUTGOING = "One-Way: Outgoing"
    ONE_WAY_INCOMING = "One-Way: Incoming"
    TWO_WAY = "Two-Way"

    __str__ = str.__str__


TrustDirectionOrStr: TypeAlias = Annotated[TrustDirection | str, open_enum_validator(TrustDirection)]
