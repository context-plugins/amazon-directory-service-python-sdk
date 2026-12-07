from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSchemaExtensionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSchemaExtensionsError:
    def map(self, status_code: int, content: bytes) -> ListSchemaExtensionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_schema_extensions_error_mapper: Final[ErrorMapper[ListSchemaExtensionsErrorBody]] = _ListSchemaExtensionsError()
