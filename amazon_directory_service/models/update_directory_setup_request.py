from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_size_update_settings import DirectorySizeUpdateSettings, DirectorySizeUpdateSettingsDict
from .enums.update_type_update_directory_setup_request import UpdateTypeUpdateDirectorySetupRequestOrStr
from .network_update_settings import NetworkUpdateSettings, NetworkUpdateSettingsDict
from .os_update_settings import OsUpdateSettings, OsUpdateSettingsDict


class UpdateDirectorySetupRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory to update."""

    update_type: UpdateTypeUpdateDirectorySetupRequestOrStr = Field(alias="UpdateType")
    """The type of update to perform on the directory."""

    os_update_settings: Optional[OsUpdateSettings] = Field(default=UNSET, alias="OSUpdateSettings")
    directory_size_update_settings: Optional[DirectorySizeUpdateSettings] = Field(
        default=UNSET, alias="DirectorySizeUpdateSettings"
    )
    network_update_settings: Optional[NetworkUpdateSettings] = Field(default=UNSET, alias="NetworkUpdateSettings")
    create_snapshot_before_update: Optional[bool] = Field(default=UNSET, alias="CreateSnapshotBeforeUpdate")
    """Specifies whether to create a directory snapshot before performing the update."""


class UpdateDirectorySetupRequestDict(TypedDict):
    directory_id: str
    update_type: UpdateTypeUpdateDirectorySetupRequestOrStr
    os_update_settings: NotRequired[OsUpdateSettingsDict]
    directory_size_update_settings: NotRequired[DirectorySizeUpdateSettingsDict]
    network_update_settings: NotRequired[NetworkUpdateSettingsDict]
    create_snapshot_before_update: NotRequired[bool]
