from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIpRoutesRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier (ID) of the directory for which you want to retrieve the IP addresses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The ListIpRoutes.NextToken value from a previous call to ListIpRoutes. Pass null if this is the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Maximum number of items to return. If this value is zero, the maximum number of items is specified by the
    limitations of the operation."""


class ListIpRoutesRequestDict(TypedDict):
    directory_id: str
    next_token: NotRequired[str]
    limit: NotRequired[int]
