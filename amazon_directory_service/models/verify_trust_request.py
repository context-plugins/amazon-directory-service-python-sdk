from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VerifyTrustRequest(SdkBaseModel):
    trust_id: str = Field(alias="TrustId")
    """The unique Trust ID of the trust relationship to verify."""


class VerifyTrustRequestDict(TypedDict):
    trust_id: str
