from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.directory_unavailable_exception import DirectoryUnavailableException
from ..models.ds_data_access_denied_exception import DsDataAccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

ListGroupMembersErrorBody: TypeAlias = (
    DirectoryUnavailableException
    | DsDataAccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListGroupMembersError:
    def map(self, status_code: int, content: bytes) -> ListGroupMembersErrorBody:
        match status_code:
            case 400:
                return decode_json[DirectoryUnavailableException](content)
            case 403:
                return decode_json[DsDataAccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_group_members_error_mapper: Final[ErrorMapper[ListGroupMembersErrorBody]] = _ListGroupMembersError()
