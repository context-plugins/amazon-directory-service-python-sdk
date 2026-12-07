from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateNumberOfDomainControllersRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the directory to which the domain controllers will be added or removed."""

    desired_number: int = Field(alias="DesiredNumber")
    """The number of domain controllers desired in the directory."""


class UpdateNumberOfDomainControllersRequestDict(TypedDict):
    directory_id: str
    desired_number: int
