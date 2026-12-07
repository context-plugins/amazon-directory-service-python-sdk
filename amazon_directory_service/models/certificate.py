from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .client_cert_auth_settings import ClientCertAuthSettings, ClientCertAuthSettingsDict
from .enums.state import StateOrStr
from .enums.type import TypeOrStr


class Certificate(SdkBaseModel):
    certificate_id: Optional[str] = Field(default=UNSET, alias="CertificateId")
    """The identifier of the certificate."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The state of the certificate."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """Describes a state change for the certificate."""

    common_name: Optional[str] = Field(default=UNSET, alias="CommonName")
    """The common name for the certificate."""

    registered_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RegisteredDateTime")
    """The date and time that the certificate was registered."""

    expiry_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiryDateTime")
    """The date and time when the certificate will expire."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The function that the registered certificate performs. Valid values include ClientLDAPS or ClientCertAuth. The
    default value is ClientLDAPS."""

    client_cert_auth_settings: Optional[ClientCertAuthSettings] = Field(default=UNSET, alias="ClientCertAuthSettings")


class CertificateDict(TypedDict):
    certificate_id: NotRequired[str]
    state: NotRequired[StateOrStr]
    state_reason: NotRequired[str]
    common_name: NotRequired[str]
    registered_date_time: NotRequired[RFC3339DateTime]
    expiry_date_time: NotRequired[RFC3339DateTime]
    type_: NotRequired[TypeOrStr]
    client_cert_auth_settings: NotRequired[ClientCertAuthSettingsDict]
