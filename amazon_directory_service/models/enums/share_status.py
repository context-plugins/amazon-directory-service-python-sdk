from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShareStatus(str, Enum):
    """Current directory status of the shared Managed Microsoft AD directory."""

    SHARED = "Shared"
    PENDING_ACCEPTANCE = "PendingAcceptance"
    REJECTED = "Rejected"
    REJECTING = "Rejecting"
    REJECT_FAILED = "RejectFailed"
    SHARING = "Sharing"
    SHARE_FAILED = "ShareFailed"
    DELETED = "Deleted"
    DELETING = "Deleting"

    __str__ = str.__str__


ShareStatusOrStr: TypeAlias = Annotated[ShareStatus | str, open_enum_validator(ShareStatus)]
