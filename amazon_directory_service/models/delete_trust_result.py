from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrustResult(SdkBaseModel):
    trust_id: Optional[str] = Field(default=UNSET, alias="TrustId")
    """The Trust ID of the trust relationship that was deleted."""


class DeleteTrustResultDict(TypedDict):
    trust_id: NotRequired[str]
