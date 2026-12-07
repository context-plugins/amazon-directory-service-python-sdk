from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateComputerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateComputerError:
    def map(self, status_code: int, content: bytes) -> CreateComputerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_computer_error_mapper: Final[ErrorMapper[CreateComputerErrorBody]] = _CreateComputerError()
