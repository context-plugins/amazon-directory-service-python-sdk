from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .computer import Computer, ComputerDict


class CreateComputerResult(SdkBaseModel):
    computer: Optional[Computer] = Field(default=UNSET, alias="Computer")


class CreateComputerResultDict(TypedDict):
    computer: NotRequired[ComputerDict]
