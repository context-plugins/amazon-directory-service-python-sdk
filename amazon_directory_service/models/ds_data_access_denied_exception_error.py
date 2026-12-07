from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_iamauth import ReasonIamauthOrStr


class DsDataAccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ReasonIamauthOrStr] = Field(default=UNSET, alias="Reason")
    """Reason the request was unauthorized."""


class DsDataAccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonIamauthOrStr]
