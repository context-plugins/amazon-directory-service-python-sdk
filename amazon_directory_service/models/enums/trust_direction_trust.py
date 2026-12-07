from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustDirectionTrust(str, Enum):
    """The trust relationship direction."""

    ONE_WAY_OUTGOING = "One-Way: Outgoing"
    ONE_WAY_INCOMING = "One-Way: Incoming"
    TWO_WAY = "Two-Way"

    __str__ = str.__str__


TrustDirectionTrustOrStr: TypeAlias = Annotated[TrustDirectionTrust | str, open_enum_validator(TrustDirectionTrust)]
