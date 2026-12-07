from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelSchemaExtensionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelSchemaExtensionError:
    def map(self, status_code: int, content: bytes) -> CancelSchemaExtensionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_schema_extension_error_mapper: Final[ErrorMapper[CancelSchemaExtensionErrorBody]] = _CancelSchemaExtensionError()
