from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_access_status import DataAccessStatusOrStr


class DescribeDirectoryDataAccessResult(SdkBaseModel):
    data_access_status: Optional[DataAccessStatusOrStr] = Field(default=UNSET, alias="DataAccessStatus")
    """The current status of data access through the Directory Service Data API."""


class DescribeDirectoryDataAccessResultDict(TypedDict):
    data_access_status: NotRequired[DataAccessStatusOrStr]
