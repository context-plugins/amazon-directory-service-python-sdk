from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="RetryAfterSeconds")
    """The recommended amount of seconds to retry after a throttling exception."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
