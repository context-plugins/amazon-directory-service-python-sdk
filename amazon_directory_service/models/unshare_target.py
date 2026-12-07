from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnshareTarget(SdkBaseModel):
    id: str = Field(alias="Id")
    """Identifier of the directory consumer account."""

    type_: Literal["ACCOUNT"] = Field(default="ACCOUNT", alias="Type")
    """Type of identifier to be used in the Id field."""


class UnshareTargetDict(TypedDict):
    id: str
    type_: Literal["ACCOUNT"]
