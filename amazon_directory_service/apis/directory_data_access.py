from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.describe_directory_data_access_error import (
    DescribeDirectoryDataAccessErrorBody,
    describe_directory_data_access_error_mapper,
)
from ..errors.disable_directory_data_access_error import (
    DisableDirectoryDataAccessErrorBody,
    disable_directory_data_access_error_mapper,
)
from ..errors.enable_directory_data_access_error import (
    EnableDirectoryDataAccessErrorBody,
    enable_directory_data_access_error_mapper,
)
from ..models.enums.x_amz_target_aws_directory_service_directory_data_access_api import (
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
)
from ..models.enums.x_amz_target_disable_directory_data_access import XAmzTargetDisableDirectoryDataAccessOrStr
from ..models.enums.x_amz_target_enable_directory_data_access import XAmzTargetEnableDirectoryDataAccessOrStr
from ..server.server import Server


class DirectoryDataAccess:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DirectoryDataAccessWithRawResponse(client, server, auth)

    def describe_directory_data_access(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains status of directory data access enablement through the Directory Service Data API for the specified
        directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_directory_data_access(x_amz_target, request_options=request_options)
        )

    def disable_directory_data_access(
        self,
        x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_directory_data_access(x_amz_target, request_options=request_options)
        )

    def enable_directory_data_access(
        self,
        x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_directory_data_access(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DirectoryDataAccessWithRawResponse:
        return self._with_raw_response


class AsyncDirectoryDataAccess:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDirectoryDataAccessWithRawResponse(client, server, auth)

    async def describe_directory_data_access(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains status of directory data access enablement through the Directory Service Data API for the specified
        directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_directory_data_access(x_amz_target, request_options=request_options)
        )

    async def disable_directory_data_access(
        self,
        x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deactivates access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_directory_data_access(x_amz_target, request_options=request_options)
        )

    async def enable_directory_data_access(
        self,
        x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_directory_data_access(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDirectoryDataAccessWithRawResponse:
        return self._with_raw_response


class DirectoryDataAccessWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_directory_data_access(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDirectoryDataAccessErrorBody]:
        """Obtains status of directory data access enablement through the Directory Service Data API for the specified
        directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDirectoryDataAccess"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_directory_data_access_error_mapper,
            request_options=request_options,
        )

    def disable_directory_data_access(
        self,
        x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableDirectoryDataAccessErrorBody]:
        """Deactivates access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableDirectoryDataAccess"),
            headers=[
                param[XAmzTargetDisableDirectoryDataAccessOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_directory_data_access_error_mapper,
            request_options=request_options,
        )

    def enable_directory_data_access(
        self,
        x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableDirectoryDataAccessErrorBody]:
        """Enables access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableDirectoryDataAccess"),
            headers=[
                param[XAmzTargetEnableDirectoryDataAccessOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_directory_data_access_error_mapper,
            request_options=request_options,
        )


class AsyncDirectoryDataAccessWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_directory_data_access(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDirectoryDataAccessErrorBody]:
        """Obtains status of directory data access enablement through the Directory Service Data API for the specified
        directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDirectoryDataAccess"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_directory_data_access_error_mapper,
            request_options=request_options,
        )

    async def disable_directory_data_access(
        self,
        x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableDirectoryDataAccessErrorBody]:
        """Deactivates access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableDirectoryDataAccess"),
            headers=[
                param[XAmzTargetDisableDirectoryDataAccessOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_directory_data_access_error_mapper,
            request_options=request_options,
        )

    async def enable_directory_data_access(
        self,
        x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableDirectoryDataAccessErrorBody]:
        """Enables access to directory data via the Directory Service Data API for the specified directory. For more
        information, see Directory Service Data API Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableDirectoryDataAccess"),
            headers=[
                param[XAmzTargetEnableDirectoryDataAccessOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_directory_data_access_error_mapper,
            request_options=request_options,
        )
