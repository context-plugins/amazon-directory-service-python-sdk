from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterCertificateRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    certificate_id: str = Field(alias="CertificateId")
    """The identifier of the certificate."""


class DeregisterCertificateRequestDict(TypedDict):
    directory_id: str
    certificate_id: str
