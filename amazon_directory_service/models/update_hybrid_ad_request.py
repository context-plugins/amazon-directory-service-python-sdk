from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hybrid_administrator_account_update import HybridAdministratorAccountUpdate, HybridAdministratorAccountUpdateDict
from .hybrid_customer_instances_settings import HybridCustomerInstancesSettings, HybridCustomerInstancesSettingsDict


class UpdateHybridAdRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the hybrid directory to update."""

    hybrid_administrator_account_update: Optional[HybridAdministratorAccountUpdate] = Field(
        default=UNSET, alias="HybridAdministratorAccountUpdate"
    )
    self_managed_instances_settings: Optional[HybridCustomerInstancesSettings] = Field(
        default=UNSET, alias="SelfManagedInstancesSettings"
    )


class UpdateHybridAdRequestDict(TypedDict):
    directory_id: str
    hybrid_administrator_account_update: NotRequired[HybridAdministratorAccountUpdateDict]
    self_managed_instances_settings: NotRequired[HybridCustomerInstancesSettingsDict]
