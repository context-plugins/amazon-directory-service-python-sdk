from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustState(str, Enum):
    """The trust relationship state."""

    CREATING = "Creating"
    CREATED = "Created"
    VERIFYING = "Verifying"
    VERIFY_FAILED = "VerifyFailed"
    VERIFIED = "Verified"
    UPDATING = "Updating"
    UPDATE_FAILED = "UpdateFailed"
    UPDATED = "Updated"
    DELETING = "Deleting"
    DELETED = "Deleted"
    FAILED = "Failed"

    __str__ = str.__str__


TrustStateOrStr: TypeAlias = Annotated[TrustState | str, open_enum_validator(TrustState)]
