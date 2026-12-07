from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selective_auth_update_trust_request import SelectiveAuthUpdateTrustRequestOrStr


class UpdateTrustRequest(SdkBaseModel):
    trust_id: str = Field(alias="TrustId")
    """Identifier of the trust relationship."""

    selective_auth: Optional[SelectiveAuthUpdateTrustRequestOrStr] = Field(default=UNSET, alias="SelectiveAuth")
    """Updates selective authentication for the trust."""


class UpdateTrustRequestDict(TypedDict):
    trust_id: str
    selective_auth: NotRequired[SelectiveAuthUpdateTrustRequestOrStr]
