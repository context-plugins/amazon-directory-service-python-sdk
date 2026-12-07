from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HybridAdministratorAccountUpdate(SdkBaseModel):
    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials
    for the AD administrator user, and enables hybrid domain controllers to join the managed AD domain. For example:
    {"customerAdAdminDomainUsername":"carlos_salazar","customerAdAdminDomainPassword":"ExamplePassword123!"}."""


class HybridAdministratorAccountUpdateDict(TypedDict):
    secret_arn: str
