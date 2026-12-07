from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_controller import DomainController, DomainControllerDict


class DescribeDomainControllersResult(SdkBaseModel):
    domain_controllers: Optional[list[DomainController]] = Field(default=UNSET, alias="DomainControllers")
    """List of the DomainController objects that were retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    DescribeDomainControllers retrieve the next set of items."""


class DescribeDomainControllersResultDict(TypedDict):
    domain_controllers: NotRequired[list[DomainControllerDict]]
    next_token: NotRequired[str]
