from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeTrustsRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The Directory ID of the Amazon Web Services directory that is a part of the requested trust relationship."""

    trust_ids: Optional[list[str]] = Field(default=UNSET, alias="TrustIds")
    """A list of identifiers of the trust relationships for which to obtain the information. If this member is null, all
    trust relationships that belong to the current account are returned. An empty list results in an
    InvalidParameterException being thrown."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeTrustsResult.NextToken value from a previous call to DescribeTrusts. Pass null if this is the first
    call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of objects to return."""


class DescribeTrustsRequestDict(TypedDict):
    directory_id: NotRequired[str]
    trust_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
