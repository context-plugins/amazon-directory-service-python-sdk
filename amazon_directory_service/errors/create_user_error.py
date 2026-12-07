from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.directory_unavailable_exception import DirectoryUnavailableException
from ..models.ds_data_access_denied_exception import DsDataAccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

CreateUserErrorBody: TypeAlias = (
    DirectoryUnavailableException
    | DsDataAccessDeniedException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateUserError:
    def map(self, status_code: int, content: bytes) -> CreateUserErrorBody:
        match status_code:
            case 400:
                return decode_json[DirectoryUnavailableException](content)
            case 403:
                return decode_json[DsDataAccessDeniedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


create_user_error_mapper: Final[ErrorMapper[CreateUserErrorBody]] = _CreateUserError()
