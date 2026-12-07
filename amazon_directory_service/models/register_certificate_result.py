from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterCertificateResult(SdkBaseModel):
    certificate_id: Optional[str] = Field(default=UNSET, alias="CertificateId")
    """The identifier of the certificate."""


class RegisterCertificateResultDict(TypedDict):
    certificate_id: NotRequired[str]
