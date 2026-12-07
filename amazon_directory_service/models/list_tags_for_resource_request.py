from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """Identifier (ID) of the directory for which you want to retrieve tags."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Reserved for future use."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Reserved for future use."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_id: str
    next_token: NotRequired[str]
    limit: NotRequired[int]
