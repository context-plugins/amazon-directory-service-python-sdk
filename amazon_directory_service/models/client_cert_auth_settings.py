from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientCertAuthSettings(SdkBaseModel):
    ocsp_url: Optional[str] = Field(default=UNSET, alias="OCSPUrl")
    """Specifies the URL of the default OCSP server used to check for revocation status. A secondary value to any OCSP
    address found in the AIA extension of the user certificate."""


class ClientCertAuthSettingsDict(TypedDict):
    ocsp_url: NotRequired[str]
