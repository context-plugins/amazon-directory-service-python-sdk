from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_cert_auth_settings import ClientCertAuthSettings, ClientCertAuthSettingsDict
from .enums.type import TypeOrStr


class RegisterCertificateRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    certificate_data: str = Field(alias="CertificateData")
    """The certificate PEM string that needs to be registered."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The function that the registered certificate performs. Valid values include ClientLDAPS or ClientCertAuth. The
    default value is ClientLDAPS."""

    client_cert_auth_settings: Optional[ClientCertAuthSettings] = Field(default=UNSET, alias="ClientCertAuthSettings")


class RegisterCertificateRequestDict(TypedDict):
    directory_id: str
    certificate_data: str
    type_: NotRequired[TypeOrStr]
    client_cert_auth_settings: NotRequired[ClientCertAuthSettingsDict]
