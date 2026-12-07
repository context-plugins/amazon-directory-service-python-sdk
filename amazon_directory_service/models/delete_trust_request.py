from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrustRequest(SdkBaseModel):
    trust_id: str = Field(alias="TrustId")
    """The Trust ID of the trust relationship to be deleted."""

    delete_associated_conditional_forwarder: Optional[bool] = Field(
        default=UNSET, alias="DeleteAssociatedConditionalForwarder"
    )
    """Delete a conditional forwarder as part of a DeleteTrustRequest."""


class DeleteTrustRequestDict(TypedDict):
    trust_id: str
    delete_associated_conditional_forwarder: NotRequired[bool]
