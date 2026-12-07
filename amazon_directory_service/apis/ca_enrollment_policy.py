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
from ..errors.describe_ca_enrollment_policy_error import (
    DescribeCaEnrollmentPolicyErrorBody,
    describe_ca_enrollment_policy_error_mapper,
)
from ..errors.disable_ca_enrollment_policy_error import (
    DisableCaEnrollmentPolicyErrorBody,
    disable_ca_enrollment_policy_error_mapper,
)
from ..errors.enable_ca_enrollment_policy_error import (
    EnableCaEnrollmentPolicyErrorBody,
    enable_ca_enrollment_policy_error_mapper,
)
from ..models.enums.x_amz_target_aws_directory_service_ca_enrollment_policy_api import (
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
)
from ..models.enums.x_amz_target_disable_ca_enrollment_policy import XAmzTargetDisableCaEnrollmentPolicyOrStr
from ..models.enums.x_amz_target_enable_ca_enrollment_policy import XAmzTargetEnableCaEnrollmentPolicyOrStr
from ..server.server import Server


class CaEnrollmentPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CaEnrollmentPolicyWithRawResponse(client, server, auth)

    def describe_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified
        directory. This policy determines how client certificates are automatically enrolled and managed through Amazon
        Web Services Private Certificate Authority.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    def disable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic
        certificate enrollment and management for domain-joined clients, but does not affect existing certificates.
        Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing
        certificates remain valid and functional until they expire.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; DisableAlreadyInProgressException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    def enable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined
        clients to automatically request and receive certificates from the specified Amazon Web Services Private
        Certificate Authority. Before enabling CA enrollment, ensure that the PCA connector is properly configured and
        accessible from the directory. The connector must be in an active state and have the necessary permissions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; EnableAlreadyInProgressException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CaEnrollmentPolicyWithRawResponse:
        return self._with_raw_response


class AsyncCaEnrollmentPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCaEnrollmentPolicyWithRawResponse(client, server, auth)

    async def describe_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified
        directory. This policy determines how client certificates are automatically enrolled and managed through Amazon
        Web Services Private Certificate Authority.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    async def disable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic
        certificate enrollment and management for domain-joined clients, but does not affect existing certificates.
        Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing
        certificates remain valid and functional until they expire.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; DisableAlreadyInProgressException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    async def enable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined
        clients to automatically request and receive certificates from the specified Amazon Web Services Private
        Certificate Authority. Before enabling CA enrollment, ensure that the PCA connector is properly configured and
        accessible from the directory. The connector must be in an active state and have the necessary permissions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; EnableAlreadyInProgressException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_ca_enrollment_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCaEnrollmentPolicyWithRawResponse:
        return self._with_raw_response


class CaEnrollmentPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCaEnrollmentPolicyErrorBody]:
        """Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified
        directory. This policy determines how client certificates are automatically enrolled and managed through Amazon
        Web Services Private Certificate Authority.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )

    def disable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableCaEnrollmentPolicyErrorBody]:
        """Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic
        certificate enrollment and management for domain-joined clients, but does not affect existing certificates.
        Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing
        certificates remain valid and functional until they expire.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetDisableCaEnrollmentPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )

    def enable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableCaEnrollmentPolicyErrorBody]:
        """Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined
        clients to automatically request and receive certificates from the specified Amazon Web Services Private
        Certificate Authority. Before enabling CA enrollment, ensure that the PCA connector is properly configured and
        accessible from the directory. The connector must be in an active state and have the necessary permissions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetEnableCaEnrollmentPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )


class AsyncCaEnrollmentPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCaEnrollmentPolicyErrorBody]:
        """Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified
        directory. This policy determines how client certificates are automatically enrolled and managed through Amazon
        Web Services Private Certificate Authority.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )

    async def disable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableCaEnrollmentPolicyErrorBody]:
        """Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic
        certificate enrollment and management for domain-joined clients, but does not affect existing certificates.
        Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing
        certificates remain valid and functional until they expire.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetDisableCaEnrollmentPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )

    async def enable_ca_enrollment_policy(
        self,
        x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableCaEnrollmentPolicyErrorBody]:
        """Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined
        clients to automatically request and receive certificates from the specified Amazon Web Services Private
        Certificate Authority. Before enabling CA enrollment, ensure that the PCA connector is properly configured and
        accessible from the directory. The connector must be in an active state and have the necessary permissions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableCAEnrollmentPolicy"),
            headers=[
                param[XAmzTargetEnableCaEnrollmentPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_ca_enrollment_policy_error_mapper,
            request_options=request_options,
        )
