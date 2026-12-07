from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConditionalForwarderRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The directory ID for which you are deleting the conditional forwarder."""

    remote_domain_name: str = Field(alias="RemoteDomainName")
    """The fully qualified domain name (FQDN) of the remote domain with which you are deleting the conditional
    forwarder."""


class DeleteConditionalForwarderRequestDict(TypedDict):
    directory_id: str
    remote_domain_name: str
