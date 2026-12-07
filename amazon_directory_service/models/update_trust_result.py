from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateTrustResult(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    trust_id: Optional[str] = Field(default=UNSET, alias="TrustId")
    """Identifier of the trust relationship."""


class UpdateTrustResultDict(TypedDict):
    request_id: NotRequired[str]
    trust_id: NotRequired[str]
