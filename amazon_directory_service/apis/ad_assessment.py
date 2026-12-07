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
from ..errors.delete_ad_assessment_error import DeleteAdAssessmentErrorBody, delete_ad_assessment_error_mapper
from ..errors.describe_ad_assessment_error import DescribeAdAssessmentErrorBody, describe_ad_assessment_error_mapper
from ..errors.list_ad_assessments_error import ListAdAssessmentsErrorBody, list_ad_assessments_error_mapper
from ..errors.start_ad_assessment_error import StartAdAssessmentErrorBody, start_ad_assessment_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_ad_assessment import XAmzTargetDescribeAdAssessmentOrStr
from ..models.enums.x_amz_target_list_ad_assessments import XAmzTargetListAdAssessmentsOrStr
from ..models.enums.x_amz_target_start_ad_assessment import XAmzTargetStartAdAssessmentOrStr
from ..server.server import Server


class AdAssessment:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdAssessmentWithRawResponse(client, server, auth)

    def delete_ad_assessment(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a directory assessment and all associated data. This operation permanently removes the assessment
        results, validation reports, and configuration information. You cannot delete system-initiated assessments. You
        can delete customer-created assessments even if they are in progress.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ad_assessment(x_amz_target, request_options=request_options))

    def describe_ad_assessment(
        self, x_amz_target: XAmzTargetDescribeAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves detailed information about a directory assessment, including its current status, validation
        results, and configuration details. Use this operation to monitor assessment progress and review results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ad_assessment(x_amz_target, request_options=request_options))

    def list_ad_assessments(
        self, x_amz_target: XAmzTargetListAdAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use
        this operation to monitor assessment status and manage multiple assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_ad_assessments(x_amz_target, request_options=request_options))

    def start_ad_assessment(
        self, x_amz_target: XAmzTargetStartAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The
        assessment checks compatibility and connectivity of the self-managed AD environment. A directory assessment is
        automatically created when you create a hybrid directory. There are two types of assessments: CUSTOMER and
        SYSTEM. Your Amazon Web Services account has a limit of 100 CUSTOMER directory assessments. The assessment
        process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can
        monitor it with DescribeADAssessment. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps,
        meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance
        i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. Note: You must provide exactly one DirectoryId or AssessmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_ad_assessment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AdAssessmentWithRawResponse:
        return self._with_raw_response


class AsyncAdAssessment:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdAssessmentWithRawResponse(client, server, auth)

    async def delete_ad_assessment(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a directory assessment and all associated data. This operation permanently removes the assessment
        results, validation reports, and configuration information. You cannot delete system-initiated assessments. You
        can delete customer-created assessments even if they are in progress.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_ad_assessment(x_amz_target, request_options=request_options))

    async def describe_ad_assessment(
        self,
        x_amz_target: XAmzTargetDescribeAdAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information about a directory assessment, including its current status, validation
        results, and configuration details. Use this operation to monitor assessment progress and review results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ad_assessment(x_amz_target, request_options=request_options)
        )

    async def list_ad_assessments(
        self,
        x_amz_target: XAmzTargetListAdAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use
        this operation to monitor assessment status and manage multiple assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_ad_assessments(x_amz_target, request_options=request_options))

    async def start_ad_assessment(
        self,
        x_amz_target: XAmzTargetStartAdAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The
        assessment checks compatibility and connectivity of the self-managed AD environment. A directory assessment is
        automatically created when you create a hybrid directory. There are two types of assessments: CUSTOMER and
        SYSTEM. Your Amazon Web Services account has a limit of 100 CUSTOMER directory assessments. The assessment
        process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can
        monitor it with DescribeADAssessment. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps,
        meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance
        i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. Note: You must provide exactly one DirectoryId or AssessmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_ad_assessment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAdAssessmentWithRawResponse:
        return self._with_raw_response


class AdAssessmentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ad_assessment(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAdAssessmentErrorBody]:
        """Deletes a directory assessment and all associated data. This operation permanently removes the assessment
        results, validation reports, and configuration information. You cannot delete system-initiated assessments. You
        can delete customer-created assessments even if they are in progress.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteADAssessment"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_ad_assessment_error_mapper,
            request_options=request_options,
        )

    def describe_ad_assessment(
        self, x_amz_target: XAmzTargetDescribeAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAdAssessmentErrorBody]:
        """Retrieves detailed information about a directory assessment, including its current status, validation
        results, and configuration details. Use this operation to monitor assessment progress and review results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeADAssessment"),
            headers=[
                param[XAmzTargetDescribeAdAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_ad_assessment_error_mapper,
            request_options=request_options,
        )

    def list_ad_assessments(
        self, x_amz_target: XAmzTargetListAdAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAdAssessmentsErrorBody]:
        """Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use
        this operation to monitor assessment status and manage multiple assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListADAssessments"),
            headers=[
                param[XAmzTargetListAdAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_ad_assessments_error_mapper,
            request_options=request_options,
        )

    def start_ad_assessment(
        self, x_amz_target: XAmzTargetStartAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartAdAssessmentErrorBody]:
        """Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The
        assessment checks compatibility and connectivity of the self-managed AD environment. A directory assessment is
        automatically created when you create a hybrid directory. There are two types of assessments: CUSTOMER and
        SYSTEM. Your Amazon Web Services account has a limit of 100 CUSTOMER directory assessments. The assessment
        process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can
        monitor it with DescribeADAssessment. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps,
        meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance
        i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. Note: You must provide exactly one DirectoryId or AssessmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartADAssessment"),
            headers=[
                param[XAmzTargetStartAdAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_ad_assessment_error_mapper,
            request_options=request_options,
        )


class AsyncAdAssessmentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ad_assessment(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAdAssessmentErrorBody]:
        """Deletes a directory assessment and all associated data. This operation permanently removes the assessment
        results, validation reports, and configuration information. You cannot delete system-initiated assessments. You
        can delete customer-created assessments even if they are in progress.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteADAssessment"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_ad_assessment_error_mapper,
            request_options=request_options,
        )

    async def describe_ad_assessment(
        self,
        x_amz_target: XAmzTargetDescribeAdAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAdAssessmentErrorBody]:
        """Retrieves detailed information about a directory assessment, including its current status, validation
        results, and configuration details. Use this operation to monitor assessment progress and review results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeADAssessment"),
            headers=[
                param[XAmzTargetDescribeAdAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_ad_assessment_error_mapper,
            request_options=request_options,
        )

    async def list_ad_assessments(
        self,
        x_amz_target: XAmzTargetListAdAssessmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAdAssessmentsErrorBody]:
        """Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use
        this operation to monitor assessment status and manage multiple assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListADAssessments"),
            headers=[
                param[XAmzTargetListAdAssessmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_ad_assessments_error_mapper,
            request_options=request_options,
        )

    async def start_ad_assessment(
        self,
        x_amz_target: XAmzTargetStartAdAssessmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartAdAssessmentErrorBody]:
        """Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The
        assessment checks compatibility and connectivity of the self-managed AD environment. A directory assessment is
        automatically created when you create a hybrid directory. There are two types of assessments: CUSTOMER and
        SYSTEM. Your Amazon Web Services account has a limit of 100 CUSTOMER directory assessments. The assessment
        process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can
        monitor it with DescribeADAssessment. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps,
        meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance
        i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. Note: You must provide exactly one DirectoryId or AssessmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartADAssessment"),
            headers=[
                param[XAmzTargetStartAdAssessmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_ad_assessment_error_mapper,
            request_options=request_options,
        )
