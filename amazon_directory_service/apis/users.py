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
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.describe_user_error import DescribeUserErrorBody, describe_user_error_mapper
from ..errors.disable_user_error import DisableUserErrorBody, disable_user_error_mapper
from ..errors.list_users_error import ListUsersErrorBody, list_users_error_mapper
from ..errors.search_users_error import SearchUsersErrorBody, search_users_error_mapper
from ..errors.update_user_error import UpdateUserErrorBody, update_user_error_mapper
from ..models.create_user_result import CreateUserResult
from ..models.describe_user_result import DescribeUserResult
from ..models.list_users_result import ListUsersResult
from ..models.search_users_result import SearchUsersResult
from ..models.users_create_user_request import UsersCreateUserRequest, UsersCreateUserRequestDict
from ..models.users_delete_user_request import UsersDeleteUserRequest, UsersDeleteUserRequestDict
from ..models.users_describe_user_request import UsersDescribeUserRequest, UsersDescribeUserRequestDict
from ..models.users_disable_user_request import UsersDisableUserRequest, UsersDisableUserRequestDict
from ..models.users_list_users_request import UsersListUsersRequest, UsersListUsersRequestDict
from ..models.users_search_users_request import UsersSearchUsersRequest, UsersSearchUsersRequestDict
from ..models.users_update_user_request import UsersUpdateUserRequest, UsersUpdateUserRequestDict
from ..server.server import Server


class Users:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsersWithRawResponse(client, server, auth)

    def create_user(
        self,
        directory_id: str,
        *,
        body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUserResult:
        """Creates a new user.

        Args:
            directory_id: The identifier (ID) of the directory that’s associated with the user.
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
        return unwrap(self._with_raw_response.create_user(directory_id, body=body, request_options=request_options))

    def delete_user(
        self,
        directory_id: str,
        *,
        body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
        return unwrap(self._with_raw_response.delete_user(directory_id, body=body, request_options=request_options))

    def describe_user(
        self,
        directory_id: str,
        *,
        body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeUserResult:
        """Returns information about a specific user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
        return unwrap(self._with_raw_response.describe_user(directory_id, body=body, request_options=request_options))

    def disable_user(
        self,
        directory_id: str,
        *,
        body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deactivates an active user account. For information about how to enable an inactive user account, see
        ResetUserPassword in the Directory Service API Reference.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
        return unwrap(self._with_raw_response.disable_user(directory_id, body=body, request_options=request_options))

    def list_users(
        self,
        directory_id: str,
        *,
        body: UsersListUsersRequest | UsersListUsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUsersResult:
        """Returns user information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListUsers.NextToken member
        contains a token that you pass in the next call to ListUsers. This retrieves the next set of items. You can also
        specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_users(directory_id, body=body, request_options=request_options))

    def search_users(
        self,
        directory_id: str,
        *,
        body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchUsersResult:
        """Searches the specified directory for a user. You can find users that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchUsers.NextToken member contains a token that you pass in the next call to SearchUsers. This retrieves the
        next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DirectoryUnavailableException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``DirectoryUnavailableException | DsDataAccessDeniedException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.search_users(directory_id, body=body, request_options=request_options))

    def update_user(
        self,
        directory_id: str,
        *,
        body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates user information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
        return unwrap(self._with_raw_response.update_user(directory_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UsersWithRawResponse:
        return self._with_raw_response


class AsyncUsers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsersWithRawResponse(client, server, auth)

    async def create_user(
        self,
        directory_id: str,
        *,
        body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUserResult:
        """Creates a new user.

        Args:
            directory_id: The identifier (ID) of the directory that’s associated with the user.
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
            await self._with_raw_response.create_user(directory_id, body=body, request_options=request_options)
        )

    async def delete_user(
        self,
        directory_id: str,
        *,
        body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.delete_user(directory_id, body=body, request_options=request_options)
        )

    async def describe_user(
        self,
        directory_id: str,
        *,
        body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeUserResult:
        """Returns information about a specific user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.describe_user(directory_id, body=body, request_options=request_options)
        )

    async def disable_user(
        self,
        directory_id: str,
        *,
        body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deactivates an active user account. For information about how to enable an inactive user account, see
        ResetUserPassword in the Directory Service API Reference.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.disable_user(directory_id, body=body, request_options=request_options)
        )

    async def list_users(
        self,
        directory_id: str,
        *,
        body: UsersListUsersRequest | UsersListUsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUsersResult:
        """Returns user information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListUsers.NextToken member
        contains a token that you pass in the next call to ListUsers. This retrieves the next set of items. You can also
        specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.list_users(directory_id, body=body, request_options=request_options)
        )

    async def search_users(
        self,
        directory_id: str,
        *,
        body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchUsersResult:
        """Searches the specified directory for a user. You can find users that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchUsers.NextToken member contains a token that you pass in the next call to SearchUsers. This retrieves the
        next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.search_users(directory_id, body=body, request_options=request_options)
        )

    async def update_user(
        self,
        directory_id: str,
        *,
        body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates user information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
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
            await self._with_raw_response.update_user(directory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUsersWithRawResponse:
        return self._with_raw_response


class UsersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user(
        self,
        directory_id: str,
        *,
        body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserResult, CreateUserErrorBody]:
        """Creates a new user.

        Args:
            directory_id: The identifier (ID) of the directory that’s associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/CreateUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersCreateUserRequest | UsersCreateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUserResult],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self,
        directory_id: str,
        *,
        body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteUserErrorBody]:
        """Deletes a user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DeleteUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDeleteUserRequest | UsersDeleteUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def describe_user(
        self,
        directory_id: str,
        *,
        body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeUserResult, DescribeUserErrorBody]:
        """Returns information about a specific user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DescribeUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDescribeUserRequest | UsersDescribeUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeUserResult],
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    def disable_user(
        self,
        directory_id: str,
        *,
        body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisableUserErrorBody]:
        """Deactivates an active user account. For information about how to enable an inactive user account, see
        ResetUserPassword in the Directory Service API Reference.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DisableUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDisableUserRequest | UsersDisableUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disable_user_error_mapper,
            request_options=request_options,
        )

    def list_users(
        self,
        directory_id: str,
        *,
        body: UsersListUsersRequest | UsersListUsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsersResult, ListUsersErrorBody]:
        """Returns user information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListUsers.NextToken member
        contains a token that you pass in the next call to ListUsers. This retrieves the next set of items. You can also
        specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/ListUsers"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersListUsersRequest | UsersListUsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUsersResult],
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    def search_users(
        self,
        directory_id: str,
        *,
        body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchUsersResult, SearchUsersErrorBody]:
        """Searches the specified directory for a user. You can find users that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchUsers.NextToken member contains a token that you pass in the next call to SearchUsers. This retrieves the
        next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/SearchUsers"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersSearchUsersRequest | UsersSearchUsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchUsersResult],
            error_mapper=search_users_error_mapper,
            request_options=request_options,
        )

    def update_user(
        self,
        directory_id: str,
        *,
        body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateUserErrorBody]:
        """Updates user information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/UpdateUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersUpdateUserRequest | UsersUpdateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )


class AsyncUsersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user(
        self,
        directory_id: str,
        *,
        body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserResult, CreateUserErrorBody]:
        """Creates a new user.

        Args:
            directory_id: The identifier (ID) of the directory that’s associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/CreateUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersCreateUserRequest | UsersCreateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUserResult],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self,
        directory_id: str,
        *,
        body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteUserErrorBody]:
        """Deletes a user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DeleteUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDeleteUserRequest | UsersDeleteUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def describe_user(
        self,
        directory_id: str,
        *,
        body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeUserResult, DescribeUserErrorBody]:
        """Returns information about a specific user.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DescribeUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDescribeUserRequest | UsersDescribeUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeUserResult],
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    async def disable_user(
        self,
        directory_id: str,
        *,
        body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisableUserErrorBody]:
        """Deactivates an active user account. For information about how to enable an inactive user account, see
        ResetUserPassword in the Directory Service API Reference.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/DisableUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersDisableUserRequest | UsersDisableUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disable_user_error_mapper,
            request_options=request_options,
        )

    async def list_users(
        self,
        directory_id: str,
        *,
        body: UsersListUsersRequest | UsersListUsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsersResult, ListUsersErrorBody]:
        """Returns user information for the specified directory. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListUsers.NextToken member
        contains a token that you pass in the next call to ListUsers. This retrieves the next set of items. You can also
        specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/ListUsers"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersListUsersRequest | UsersListUsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUsersResult],
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    async def search_users(
        self,
        directory_id: str,
        *,
        body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchUsersResult, SearchUsersErrorBody]:
        """Searches the specified directory for a user. You can find users that match the SearchString parameter with
        the value of their attributes included in the SearchString parameter. This operation supports pagination with
        the use of the NextToken request and response parameters. If more results are available, the
        SearchUsers.NextToken member contains a token that you pass in the next call to SearchUsers. This retrieves the
        next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/SearchUsers"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersSearchUsersRequest | UsersSearchUsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchUsersResult],
            error_mapper=search_users_error_mapper,
            request_options=request_options,
        )

    async def update_user(
        self,
        directory_id: str,
        *,
        body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateUserErrorBody]:
        """Updates user information.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the user.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api("/Users/UpdateUser"),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersUpdateUserRequest | UsersUpdateUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )
