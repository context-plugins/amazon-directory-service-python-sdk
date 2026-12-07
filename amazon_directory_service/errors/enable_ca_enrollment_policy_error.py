from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableCaEnrollmentPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableCaEnrollmentPolicyError:
    def map(self, status_code: int, content: bytes) -> EnableCaEnrollmentPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_ca_enrollment_policy_error_mapper: Final[
    ErrorMapper[EnableCaEnrollmentPolicyErrorBody]
] = _EnableCaEnrollmentPolicyError()
