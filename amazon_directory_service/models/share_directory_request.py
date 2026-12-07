from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.share_method_share_directory_request import ShareMethodShareDirectoryRequestOrStr
from .share_target import ShareTarget, ShareTargetDict


class ShareDirectoryRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the Managed Microsoft AD directory that you want to share with other Amazon Web Services
    accounts."""

    share_notes: Optional[str] = Field(default=UNSET, alias="ShareNotes")
    """A directory share request that is sent by the directory owner to the directory consumer. The request includes a
    typed message to help the directory consumer administrator determine whether to approve or reject the share
    invitation."""

    share_target: ShareTarget = Field(alias="ShareTarget")
    share_method: ShareMethodShareDirectoryRequestOrStr = Field(alias="ShareMethod")
    """The method used when sharing a directory to determine whether the directory should be shared within your Amazon
    Web Services organization (ORGANIZATIONS) or with any Amazon Web Services account by sending a directory sharing
    request (HANDSHAKE)."""


class ShareDirectoryRequestDict(TypedDict):
    directory_id: str
    share_notes: NotRequired[str]
    share_target: ShareTargetDict
    share_method: ShareMethodShareDirectoryRequestOrStr
