from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAdAssessmentsRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory for which to list assessments. If not specified, all assessments in your account
    are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from a previous request to ListADAssessments. Pass null if this is the first request."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of assessment summaries to return."""


class ListAdAssessmentsRequestDict(TypedDict):
    directory_id: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
