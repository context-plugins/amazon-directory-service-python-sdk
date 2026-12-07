from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShareMethodShareDirectoryRequest(str, Enum):
    """The method used when sharing a directory to determine whether the directory should be shared within your Amazon
    Web Services organization (ORGANIZATIONS) or with any Amazon Web Services account by sending a directory sharing
    request (HANDSHAKE)."""

    ORGANIZATIONS = "ORGANIZATIONS"
    HANDSHAKE = "HANDSHAKE"

    __str__ = str.__str__


ShareMethodShareDirectoryRequestOrStr: TypeAlias = Annotated[
    ShareMethodShareDirectoryRequest | str, open_enum_validator(ShareMethodShareDirectoryRequest)
]
