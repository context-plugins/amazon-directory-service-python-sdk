from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeCaEnrollmentPolicyRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to retrieve the CA enrollment policy information."""


class DescribeCaEnrollmentPolicyRequestDict(TypedDict):
    directory_id: str
