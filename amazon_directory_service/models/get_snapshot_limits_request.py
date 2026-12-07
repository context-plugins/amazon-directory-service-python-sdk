from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSnapshotLimitsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Contains the identifier of the directory to obtain the limits for."""


class GetSnapshotLimitsRequestDict(TypedDict):
    directory_id: str
