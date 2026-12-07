from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnableCaEnrollmentPolicyRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to enable the CA enrollment policy."""

    pca_connector_arn: str = Field(alias="PcaConnectorArn")
    """The Amazon Resource Name (ARN) of the Private Certificate Authority (PCA) connector to use for automatic
    certificate enrollment. This connector must be properly configured and accessible from the directory. The ARN format
    is: arn:aws:pca-connector-ad:region:account-id:connector/connector-id"""


class EnableCaEnrollmentPolicyRequestDict(TypedDict):
    directory_id: str
    pca_connector_arn: str
