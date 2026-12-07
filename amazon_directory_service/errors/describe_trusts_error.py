from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTrustsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTrustsError:
    def map(self, status_code: int, content: bytes) -> DescribeTrustsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_trusts_error_mapper: Final[ErrorMapper[DescribeTrustsErrorBody]] = _DescribeTrustsError()
