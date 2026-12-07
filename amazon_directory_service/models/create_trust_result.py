from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTrustResult(SdkBaseModel):
    trust_id: Optional[str] = Field(default=UNSET, alias="TrustId")
    """A unique identifier for the trust relationship that was created."""


class CreateTrustResultDict(TypedDict):
    trust_id: NotRequired[str]
