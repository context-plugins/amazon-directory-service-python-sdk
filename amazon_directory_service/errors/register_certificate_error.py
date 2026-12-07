from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterCertificateError:
    def map(self, status_code: int, content: bytes) -> RegisterCertificateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_certificate_error_mapper: Final[ErrorMapper[RegisterCertificateErrorBody]] = _RegisterCertificateError()
