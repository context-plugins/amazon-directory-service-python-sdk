from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartSchemaExtensionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartSchemaExtensionError:
    def map(self, status_code: int, content: bytes) -> StartSchemaExtensionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_schema_extension_error_mapper: Final[ErrorMapper[StartSchemaExtensionErrorBody]] = _StartSchemaExtensionError()
