from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcceptSharedDirectoryRequest(SdkBaseModel):
    shared_directory_id: str = Field(alias="SharedDirectoryId")
    """Identifier of the shared directory in the directory consumer account. This identifier is different for each
    directory owner account."""


class AcceptSharedDirectoryRequestDict(TypedDict):
    shared_directory_id: str
