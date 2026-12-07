from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class DescribeCertificateResult(SdkBaseModel):
    certificate: Optional[Certificate] = Field(default=UNSET, alias="Certificate")


class DescribeCertificateResultDict(TypedDict):
    certificate: NotRequired[CertificateDict]
