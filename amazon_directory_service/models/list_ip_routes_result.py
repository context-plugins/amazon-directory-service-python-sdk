from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_route_info import IpRouteInfo, IpRouteInfoDict


class ListIpRoutesResult(SdkBaseModel):
    ip_routes_info: Optional[list[IpRouteInfo]] = Field(default=UNSET, alias="IpRoutesInfo")
    """A list of IpRoutes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    ListIpRoutes to retrieve the next set of items."""


class ListIpRoutesResultDict(TypedDict):
    ip_routes_info: NotRequired[list[IpRouteInfoDict]]
    next_token: NotRequired[str]
