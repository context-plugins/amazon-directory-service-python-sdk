from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpRouteStatusMsg(str, Enum):
    """The status of the IP address block."""

    ADDING = "Adding"
    ADDED = "Added"
    REMOVING = "Removing"
    REMOVED = "Removed"
    ADD_FAILED = "AddFailed"
    REMOVE_FAILED = "RemoveFailed"

    __str__ = str.__str__


IpRouteStatusMsgOrStr: TypeAlias = Annotated[IpRouteStatusMsg | str, open_enum_validator(IpRouteStatusMsg)]
