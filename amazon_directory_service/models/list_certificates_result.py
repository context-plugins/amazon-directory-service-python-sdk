from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_info import CertificateInfo, CertificateInfoDict


class ListCertificatesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Indicates whether another page of certificates is available when the number of available certificates exceeds the
    page limit."""

    certificates_info: Optional[list[CertificateInfo]] = Field(default=UNSET, alias="CertificatesInfo")
    """A list of certificates with basic details including certificate ID, certificate common name, certificate
    state."""


class ListCertificatesResultDict(TypedDict):
    next_token: NotRequired[str]
    certificates_info: NotRequired[list[CertificateInfoDict]]
