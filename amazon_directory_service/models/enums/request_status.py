from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequestStatus(str, Enum):
    """The overall status of the request to update the directory setting request. If the directory setting is deployed
    in more than one region, and the request fails in any region, the overall status is Failed."""

    REQUESTED = "Requested"
    UPDATING = "Updating"
    UPDATED = "Updated"
    FAILED = "Failed"
    DEFAULT = "Default"

    __str__ = str.__str__


RequestStatusOrStr: TypeAlias = Annotated[RequestStatus | str, open_enum_validator(RequestStatus)]
