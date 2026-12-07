from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust import Trust, TrustDict


class DescribeTrustsResult(SdkBaseModel):
    trusts: Optional[list[Trust]] = Field(default=UNSET, alias="Trusts")
    """The list of Trust objects that were retrieved. It is possible that this list contains less than the number of
    items specified in the Limit member of the request. This occurs if there are less than the requested number of items
    left to retrieve, or if the limitations of the operation have been exceeded."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    DescribeTrusts to retrieve the next set of items."""


class DescribeTrustsResultDict(TypedDict):
    trusts: NotRequired[list[TrustDict]]
    next_token: NotRequired[str]
