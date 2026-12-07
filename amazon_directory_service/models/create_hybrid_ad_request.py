from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateHybridAdRequest(SdkBaseModel):
    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials
    for the service account used to join hybrid domain controllers to your self-managed AD domain. This secret is used
    once and not stored. The secret must contain key-value pairs with keys matching customerAdAdminDomainUsername and
    customerAdAdminDomainPassword. For example:
    {"customerAdAdminDomainUsername":"carlos_salazar","customerAdAdminDomainPassword":"ExamplePassword123!"}."""

    assessment_id: str = Field(alias="AssessmentId")
    """The unique identifier of the successful directory assessment that validates your self-managed AD environment. You
    must have a successful directory assessment before you create a hybrid directory."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the directory. Each tag consists of a key and value pair. You can specify multiple
    tags as a list."""


class CreateHybridAdRequestDict(TypedDict):
    secret_arn: str
    assessment_id: str
    tags: NotRequired[list[TagModelDict]]
