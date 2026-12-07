from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_type import UpdateTypeOrStr


class DescribeUpdateDirectoryRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The unique identifier of the directory."""

    update_type: UpdateTypeOrStr = Field(alias="UpdateType")
    """The type of updates you want to describe for the directory."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeUpdateDirectoryResult. NextToken value from a previous call to DescribeUpdateDirectory. Pass null if
    this is the first call."""


class DescribeUpdateDirectoryRequestDict(TypedDict):
    directory_id: str
    update_type: UpdateTypeOrStr
    region_name: NotRequired[str]
    next_token: NotRequired[str]
