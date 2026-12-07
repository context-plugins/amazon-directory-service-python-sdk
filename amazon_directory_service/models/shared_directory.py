from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.share_method import ShareMethodOrStr
from .enums.share_status import ShareStatusOrStr


class SharedDirectory(SdkBaseModel):
    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """Identifier of the directory owner account, which contains the directory that has been shared to the consumer
    account."""

    owner_directory_id: Optional[str] = Field(default=UNSET, alias="OwnerDirectoryId")
    """Identifier of the directory in the directory owner account."""

    share_method: Optional[ShareMethodOrStr] = Field(default=UNSET, alias="ShareMethod")
    """The method used when sharing a directory to determine whether the directory should be shared within your Amazon
    Web Services organization (ORGANIZATIONS) or with any Amazon Web Services account by sending a shared directory
    request (HANDSHAKE)."""

    shared_account_id: Optional[str] = Field(default=UNSET, alias="SharedAccountId")
    """Identifier of the directory consumer account that has access to the shared directory (OwnerDirectoryId) in the
    directory owner account."""

    shared_directory_id: Optional[str] = Field(default=UNSET, alias="SharedDirectoryId")
    """Identifier of the shared directory in the directory consumer account. This identifier is different for each
    directory owner account."""

    share_status: Optional[ShareStatusOrStr] = Field(default=UNSET, alias="ShareStatus")
    """Current directory status of the shared Managed Microsoft AD directory."""

    share_notes: Optional[str] = Field(default=UNSET, alias="ShareNotes")
    """A directory share request that is sent by the directory owner to the directory consumer. The request includes a
    typed message to help the directory consumer administrator determine whether to approve or reject the share
    invitation."""

    created_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDateTime")
    """The date and time that the shared directory was created."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time that the shared directory was last updated."""


class SharedDirectoryDict(TypedDict):
    owner_account_id: NotRequired[str]
    owner_directory_id: NotRequired[str]
    share_method: NotRequired[ShareMethodOrStr]
    shared_account_id: NotRequired[str]
    shared_directory_id: NotRequired[str]
    share_status: NotRequired[ShareStatusOrStr]
    share_notes: NotRequired[str]
    created_date_time: NotRequired[RFC3339DateTime]
    last_updated_date_time: NotRequired[RFC3339DateTime]
