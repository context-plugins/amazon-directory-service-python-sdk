from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    request_id: Optional[str] = Field(default=UNSET, alias="RequestId")


class CertificateAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    request_id: NotRequired[str]
