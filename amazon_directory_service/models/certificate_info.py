from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type import TypeOrStr


class CertificateInfo(SdkBaseModel):
    certificate_id: Optional[str] = Field(default=UNSET, alias="CertificateId")
    """The identifier of the certificate."""

    common_name: Optional[str] = Field(default=UNSET, alias="CommonName")
    """The common name for the certificate."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the certificate."""

    expiry_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiryDateTime")
    """The date and time when the certificate will expire."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The function that the registered certificate performs. Valid values include ClientLDAPS or ClientCertAuth. The
    default value is ClientLDAPS."""


class CertificateInfoDict(TypedDict):
    certificate_id: NotRequired[str]
    common_name: NotRequired[str]
    state: NotRequired[StateOrStr]
    expiry_date_time: NotRequired[RFC3339DateTime]
    type_: NotRequired[TypeOrStr]
