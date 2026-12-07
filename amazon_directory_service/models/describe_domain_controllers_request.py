from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDomainControllersRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the directory for which to retrieve the domain controller information."""

    domain_controller_ids: Optional[list[str]] = Field(default=UNSET, alias="DomainControllerIds")
    """A list of identifiers for the domain controllers whose information will be provided."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeDomainControllers.NextToken value from a previous call to DescribeDomainControllers. Pass null if
    this is the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to return."""


class DescribeDomainControllersRequestDict(TypedDict):
    directory_id: str
    domain_controller_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
