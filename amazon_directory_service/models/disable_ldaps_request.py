from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableLdapsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    type_: Literal["Client"] = Field(default="Client", alias="Type")
    """The type of LDAP security to enable. Currently only the value Client is supported."""


class DisableLdapsRequestDict(TypedDict):
    directory_id: str
    type_: Literal["Client"]
