from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The state of the certificate."""

    REGISTERING = "Registering"
    REGISTERED = "Registered"
    REGISTER_FAILED = "RegisterFailed"
    DEREGISTERING = "Deregistering"
    DEREGISTERED = "Deregistered"
    DEREGISTER_FAILED = "DeregisterFailed"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
