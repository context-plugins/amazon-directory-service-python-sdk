from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCertificatesRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token for requesting another page of certificates if the NextToken response element indicates that more
    certificates are available. Use the value of the returned NextToken element in your request until the token comes
    back as null. Pass null if this is the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The number of items that should show up on one page"""


class ListCertificatesRequestDict(TypedDict):
    directory_id: str
    next_token: NotRequired[str]
    limit: NotRequired[int]
