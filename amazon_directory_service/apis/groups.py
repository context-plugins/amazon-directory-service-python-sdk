from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.describe_group_error import DescribeGroupErrorBody, describe_group_error_mapper
from ..errors.list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from ..errors.search_groups_error import SearchGroupsErrorBody, search_groups_error_mapper
from ..errors.update_group_error import UpdateGroupErrorBody, update_group_error_mapper
from ..models.create_group_result import CreateGroupResult
from ..models.describe_group_result import DescribeGroupResult
from ..models.groups_create_group_request import GroupsCreateGroupRequest, GroupsCreateGroupRequestDict
from ..models.groups_delete_group_request import GroupsDeleteGroupRequest, GroupsDeleteGroupRequestDict
from ..models.groups_describe_group_request import GroupsDescribeGroupRequest, GroupsDescribeGroupRequestDict
from ..models.groups_list_groups_request import GroupsListGroupsRequest, GroupsListGroupsRequestDict
from ..models.groups_search_groups_request import GroupsSearchGroupsRequest, GroupsSearchGroupsRequestDict
from ..models.groups_update_group_request import GroupsUpdateGroupRequest, GroupsUpdateGroupRequestDict
from ..models.list_groups_result import ListGroupsResult
from ..models.search_groups_result import SearchGroupsResult
from ..server.server import Server


class Groups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupsWithRawResponse(client, server, auth)

    def create_group(
        self,
        directory_id: str,
        *,
        body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupResult:
        """Creates a new group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ThrottlingException ``error`` is ``DirectoryUnavailableException |
                DsDataAccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_group(directory_id, body=body, request_options=request_options))

    def delete_group(
        self,
        directory_id: str,
        *,
        body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``DirectoryUnavailableException | DsDataAccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_group(directory_id, body=body, request_options=request_options))

    def describe_group(
        self,
        directory_id: str,
        *,
        body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeGroupResult:
        """Returns information about a specific group.

        Args:
            directory_id: The Identifier (ID) of the directory associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``DirectoryUnavailableException |
                DsDataAccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(self._with_raw_response.describe_group(directory_id, body=body, request_options=request_options))

    def list_groups(
        self,
        directory_id: str,
        *,
        body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsResult:
        """Returns group information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroups.NextToken member
        contains a token that you pass in the next call to ListGroups. This retrieves the next set of items. You can
        also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_groups(directory_id, body=body, request_options=request_options))

    def search_groups(
        self,
        directory_id: str,
        *,
        body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchGroupsResult:
        """Searches the specified directory for a group. You can find groups that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchGroups.NextToken member contains a token that you pass in the next call to SearchGroups. This retrieves
        the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.search_groups(directory_id, body=body, request_options=request_options))

    def update_group(
        self,
        directory_id: str,
        *,
        body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates group information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``DirectoryUnavailableException | DsDataAccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_group(directory_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GroupsWithRawResponse:
        return self._with_raw_response


class AsyncGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupsWithRawResponse(client, server, auth)

    async def create_group(
        self,
        directory_id: str,
        *,
        body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupResult:
        """Creates a new group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ThrottlingException ``error`` is ``DirectoryUnavailableException |
                DsDataAccessDeniedException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_group(directory_id, body=body, request_options=request_options)
        )

    async def delete_group(
        self,
        directory_id: str,
        *,
        body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``DirectoryUnavailableException | DsDataAccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_group(directory_id, body=body, request_options=request_options)
        )

    async def describe_group(
        self,
        directory_id: str,
        *,
        body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeGroupResult:
        """Returns information about a specific group.

        Args:
            directory_id: The Identifier (ID) of the directory associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``DirectoryUnavailableException |
                DsDataAccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_group(directory_id, body=body, request_options=request_options)
        )

    async def list_groups(
        self,
        directory_id: str,
        *,
        body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsResult:
        """Returns group information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroups.NextToken member
        contains a token that you pass in the next call to ListGroups. This retrieves the next set of items. You can
        also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_groups(directory_id, body=body, request_options=request_options)
        )

    async def search_groups(
        self,
        directory_id: str,
        *,
        body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchGroupsResult:
        """Searches the specified directory for a group. You can find groups that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchGroups.NextToken member contains a token that you pass in the next call to SearchGroups. This retrieves
        the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.search_groups(directory_id, body=body, request_options=request_options)
        )

    async def update_group(
        self,
        directory_id: str,
        *,
        body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates group information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DirectoryUnavailableException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``DirectoryUnavailableException | DsDataAccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_group(directory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGroupsWithRawResponse:
        return self._with_raw_response


class GroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_group(
        self,
        directory_id: str,
        *,
        body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResult, CreateGroupErrorBody]:
        """Creates a new group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/CreateGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupResult],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self,
        directory_id: str,
        *,
        body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/DeleteGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def describe_group(
        self,
        directory_id: str,
        *,
        body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGroupResult, DescribeGroupErrorBody]:
        """Returns information about a specific group.

        Args:
            directory_id: The Identifier (ID) of the directory associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/DescribeGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeGroupResult],
            error_mapper=describe_group_error_mapper,
            request_options=request_options,
        )

    def list_groups(
        self,
        directory_id: str,
        *,
        body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResult, ListGroupsErrorBody]:
        """Returns group information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroups.NextToken member
        contains a token that you pass in the next call to ListGroups. This retrieves the next set of items. You can
        also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/ListGroups"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsListGroupsRequest | GroupsListGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupsResult],
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    def search_groups(
        self,
        directory_id: str,
        *,
        body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchGroupsResult, SearchGroupsErrorBody]:
        """Searches the specified directory for a group. You can find groups that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchGroups.NextToken member contains a token that you pass in the next call to SearchGroups. This retrieves
        the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/SearchGroups"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchGroupsResult],
            error_mapper=search_groups_error_mapper,
            request_options=request_options,
        )

    def update_group(
        self,
        directory_id: str,
        *,
        body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]:
        """Updates group information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/UpdateGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )


class AsyncGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_group(
        self,
        directory_id: str,
        *,
        body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResult, CreateGroupErrorBody]:
        """Creates a new group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/CreateGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupResult],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self,
        directory_id: str,
        *,
        body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/DeleteGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def describe_group(
        self,
        directory_id: str,
        *,
        body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeGroupResult, DescribeGroupErrorBody]:
        """Returns information about a specific group.

        Args:
            directory_id: The Identifier (ID) of the directory associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/DescribeGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeGroupResult],
            error_mapper=describe_group_error_mapper,
            request_options=request_options,
        )

    async def list_groups(
        self,
        directory_id: str,
        *,
        body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResult, ListGroupsErrorBody]:
        """Returns group information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroups.NextToken member
        contains a token that you pass in the next call to ListGroups. This retrieves the next set of items. You can
        also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/ListGroups"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsListGroupsRequest | GroupsListGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupsResult],
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    async def search_groups(
        self,
        directory_id: str,
        *,
        body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchGroupsResult, SearchGroupsErrorBody]:
        """Searches the specified directory for a group. You can find groups that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchGroups.NextToken member contains a token that you pass in the next call to SearchGroups. This retrieves
        the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/SearchGroups"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchGroupsResult],
            error_mapper=search_groups_error_mapper,
            request_options=request_options,
        )

    async def update_group(
        self,
        directory_id: str,
        *,
        body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]:
        """Updates group information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Groups/UpdateGroup"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )
