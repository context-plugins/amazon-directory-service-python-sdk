from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifyTrustResult(SdkBaseModel):
    trust_id: Optional[str] = Field(default=UNSET, alias="TrustId")
    """The unique Trust ID of the trust relationship that was verified."""


class VerifyTrustResultDict(TypedDict):
    trust_id: NotRequired[str]
