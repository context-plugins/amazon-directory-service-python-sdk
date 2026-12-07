from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthenticationFailedException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The textual message for the exception."""

    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")
    """The identifier of the request that caused the exception."""


class AuthenticationFailedExceptionDict(TypedDict):
    message: NotRequired[str]
    request_id: NotRequired[str]
