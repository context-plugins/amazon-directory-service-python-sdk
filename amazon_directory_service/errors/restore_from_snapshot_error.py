from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreFromSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreFromSnapshotError:
    def map(self, status_code: int, content: bytes) -> RestoreFromSnapshotErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_from_snapshot_error_mapper: Final[ErrorMapper[RestoreFromSnapshotErrorBody]] = _RestoreFromSnapshotError()
