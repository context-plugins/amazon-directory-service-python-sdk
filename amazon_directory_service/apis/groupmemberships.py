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
from ..errors.add_group_member_error import AddGroupMemberErrorBody, add_group_member_error_mapper
from ..errors.list_group_members_error import ListGroupMembersErrorBody, list_group_members_error_mapper
from ..errors.list_groups_for_member_error import ListGroupsForMemberErrorBody, list_groups_for_member_error_mapper
from ..errors.remove_group_member_error import RemoveGroupMemberErrorBody, remove_group_member_error_mapper
from ..models.group_memberships_add_group_member_request import (
    GroupMembershipsAddGroupMemberRequest,
    GroupMembershipsAddGroupMemberRequestDict,
)
from ..models.group_memberships_list_group_members_request import (
    GroupMembershipsListGroupMembersRequest,
    GroupMembershipsListGroupMembersRequestDict,
)
from ..models.group_memberships_list_groups_for_member_request import (
    GroupMembershipsListGroupsForMemberRequest,
    GroupMembershipsListGroupsForMemberRequestDict,
)
from ..models.group_memberships_remove_group_member_request import (
    GroupMembershipsRemoveGroupMemberRequest,
    GroupMembershipsRemoveGroupMemberRequestDict,
)
from ..models.list_group_members_result import ListGroupMembersResult
from ..models.list_groups_for_member_result import ListGroupsForMemberResult
from ..server.server import Server


class Groupmemberships:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupmembershipsWithRawResponse(client, server, auth)

    def add_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds an existing user, group, or computer as a group member.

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
            self._with_raw_response.add_group_member(directory_id, body=body, request_options=request_options)
        )

    def list_group_members(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupMembersResult:
        """Returns member information for the specified group. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupMembers.NextToken member
        contains a token that you pass in the next call to ListGroupMembers. This retrieves the next set of items. You
        can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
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
            self._with_raw_response.list_group_members(directory_id, body=body, request_options=request_options)
        )

    def list_groups_for_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsForMemberResult:
        """Returns group information for the specified member. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupsForMember.NextToken
        member contains a token that you pass in the next call to ListGroupsForMember. This retrieves the next set of
        items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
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
            self._with_raw_response.list_groups_for_member(directory_id, body=body, request_options=request_options)
        )

    def remove_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a member from a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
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
            self._with_raw_response.remove_group_member(directory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GroupmembershipsWithRawResponse:
        return self._with_raw_response


class AsyncGroupmemberships:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupmembershipsWithRawResponse(client, server, auth)

    async def add_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds an existing user, group, or computer as a group member.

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
            await self._with_raw_response.add_group_member(directory_id, body=body, request_options=request_options)
        )

    async def list_group_members(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupMembersResult:
        """Returns member information for the specified group. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupMembers.NextToken member
        contains a token that you pass in the next call to ListGroupMembers. This retrieves the next set of items. You
        can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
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
            await self._with_raw_response.list_group_members(directory_id, body=body, request_options=request_options)
        )

    async def list_groups_for_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsForMemberResult:
        """Returns group information for the specified member. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupsForMember.NextToken
        member contains a token that you pass in the next call to ListGroupsForMember. This retrieves the next set of
        items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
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
            await self._with_raw_response.list_groups_for_member(
                directory_id, body=body, request_options=request_options
            ),
        )

    async def remove_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a member from a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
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
            await self._with_raw_response.remove_group_member(directory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGroupmembershipsWithRawResponse:
        return self._with_raw_response


class GroupmembershipsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddGroupMemberErrorBody]:
        """Adds an existing user, group, or computer as a group member.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/AddGroupMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_group_member_error_mapper,
            request_options=request_options,
        )

    def list_group_members(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupMembersResult, ListGroupMembersErrorBody]:
        """Returns member information for the specified group. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupMembers.NextToken member
        contains a token that you pass in the next call to ListGroupMembers. This retrieves the next set of items. You
        can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/ListGroupMembers"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupMembersResult],
            error_mapper=list_group_members_error_mapper,
            request_options=request_options,
        )

    def list_groups_for_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsForMemberResult, ListGroupsForMemberErrorBody]:
        """Returns group information for the specified member. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupsForMember.NextToken
        member contains a token that you pass in the next call to ListGroupsForMember. This retrieves the next set of
        items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/ListGroupsForMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupsForMemberResult],
            error_mapper=list_groups_for_member_error_mapper,
            request_options=request_options,
        )

    def remove_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveGroupMemberErrorBody]:
        """Removes a member from a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/RemoveGroupMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_group_member_error_mapper,
            request_options=request_options,
        )


class AsyncGroupmembershipsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddGroupMemberErrorBody]:
        """Adds an existing user, group, or computer as a group member.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/AddGroupMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_group_member_error_mapper,
            request_options=request_options,
        )

    async def list_group_members(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupMembersResult, ListGroupMembersErrorBody]:
        """Returns member information for the specified group. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupMembers.NextToken member
        contains a token that you pass in the next call to ListGroupMembers. This retrieves the next set of items. You
        can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/ListGroupMembers"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupMembersResult],
            error_mapper=list_group_members_error_mapper,
            request_options=request_options,
        )

    async def list_groups_for_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsForMemberResult, ListGroupsForMemberErrorBody]:
        """Returns group information for the specified member. This operation supports pagination with the use of the
        NextToken request and response parameters. If more results are available, the ListGroupsForMember.NextToken
        member contains a token that you pass in the next call to ListGroupsForMember. This retrieves the next set of
        items. You can also specify a maximum number of return results with the MaxResults parameter.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/ListGroupsForMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupsForMemberResult],
            error_mapper=list_groups_for_member_error_mapper,
            request_options=request_options,
        )

    async def remove_group_member(
        self,
        directory_id: str,
        *,
        body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveGroupMemberErrorBody]:
        """Removes a member from a group.

        Args:
            directory_id: The identifier (ID) of the directory that's associated with the member.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_directory_service_groupmemberships_api(
                "/GroupMemberships/RemoveGroupMember"
            ),
            query_params=[param[str]("DirectoryId", directory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_group_member_error_mapper,
            request_options=request_options,
        )
