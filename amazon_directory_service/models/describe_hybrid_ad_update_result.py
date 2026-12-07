from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hybrid_update_activities import HybridUpdateActivities, HybridUpdateActivitiesDict


class DescribeHybridAdUpdateResult(SdkBaseModel):
    update_activities: Optional[HybridUpdateActivities] = Field(default=UNSET, alias="UpdateActivities")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent request to
    retrieve the next set of items."""


class DescribeHybridAdUpdateResultDict(TypedDict):
    update_activities: NotRequired[HybridUpdateActivitiesDict]
    next_token: NotRequired[str]
