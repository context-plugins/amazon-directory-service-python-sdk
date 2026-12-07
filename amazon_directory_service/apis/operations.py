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
from ..errors.create_hybrid_ad_error import CreateHybridAdErrorBody, create_hybrid_ad_error_mapper
from ..errors.describe_hybrid_ad_update_error import (
    DescribeHybridAdUpdateErrorBody,
    describe_hybrid_ad_update_error_mapper,
)
from ..errors.restore_from_snapshot2_error import RestoreFromSnapshot2ErrorBody, restore_from_snapshot2_error_mapper
from ..errors.share_directory2_error import ShareDirectory2ErrorBody, share_directory2_error_mapper
from ..errors.unshare_directory2_error import UnshareDirectory2ErrorBody, unshare_directory2_error_mapper
from ..errors.update_hybrid_ad_error import UpdateHybridAdErrorBody, update_hybrid_ad_error_mapper
from ..errors.verify_trust2_error import VerifyTrust2ErrorBody, verify_trust2_error_mapper
from ..models.enums.x_amz_target_create_hybrid_ad import XAmzTargetCreateHybridAdOrStr
from ..models.enums.x_amz_target_describe_hybrid_ad_update import XAmzTargetDescribeHybridAdUpdateOrStr
from ..models.enums.x_amz_target_restore_from_snapshot import XAmzTargetRestoreFromSnapshotOrStr
from ..models.enums.x_amz_target_share_directory import XAmzTargetShareDirectoryOrStr
from ..models.enums.x_amz_target_unshare_directory import XAmzTargetUnshareDirectoryOrStr
from ..models.enums.x_amz_target_update_hybrid_ad import XAmzTargetUpdateHybridAdOrStr
from ..models.enums.x_amz_target_verify_trust import XAmzTargetVerifyTrustOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_hybrid_ad(
        self, x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon
        Web Services. You must have a successful directory assessment using StartADAssessment to validate your
        environment compatibility before you use this operation. Updates are applied asynchronously. Use
        DescribeDirectories to monitor the progress of directory creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryLimitExceededException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_hybrid_ad(x_amz_target, request_options=request_options))

    def describe_hybrid_ad_update(
        self,
        x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about update activities for a hybrid directory. This operation provides details about
        configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_hybrid_ad_update(x_amz_target, request_options=request_options))

    def restore_from_snapshot2(
        self, x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any
        changes made to the directory after the snapshot date are overwritten. This action returns as soon as the
        restore operation is initiated. You can monitor the progress of the restore operation by calling the
        DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes
        to Active, the restore operation is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.restore_from_snapshot2(x_amz_target, request_options=request_options))

    def share_directory2(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another
        Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon
        Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed
        Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This
        shared directory contains the metadata to provide access to the directory within the directory owner account.
        The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter
        determines whether the specified directory can be shared between Amazon Web Services accounts inside the same
        Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with
        any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes
        parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory
        consumer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryAlreadySharedException;
                EntityDoesNotExistException; InvalidParameterException; InvalidTargetException; OrganizationsException;
                ShareLimitExceededException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.share_directory2(x_amz_target, request_options=request_options))

    def unshare_directory2(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the directory sharing between the directory owner and consumer accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryNotSharedException; EntityDoesNotExistException; InvalidTargetException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.unshare_directory2(x_amz_target, request_options=request_options))

    def update_hybrid_ad(
        self, x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator
        account or modify self-managed instance settings. Updates are applied asynchronously. Use DescribeHybridADUpdate
        to monitor the progress of configuration changes. The InstanceIds must have a one-to-one correspondence with
        CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for
        instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. You must provide at least one update to
        UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_hybrid_ad(x_amz_target, request_options=request_options))

    def verify_trust2(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This
        action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify_trust2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_hybrid_ad(
        self, x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon
        Web Services. You must have a successful directory assessment using StartADAssessment to validate your
        environment compatibility before you use this operation. Updates are applied asynchronously. Use
        DescribeDirectories to monitor the progress of directory creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryLimitExceededException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_hybrid_ad(x_amz_target, request_options=request_options))

    async def describe_hybrid_ad_update(
        self,
        x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about update activities for a hybrid directory. This operation provides details about
        configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_hybrid_ad_update(x_amz_target, request_options=request_options)
        )

    async def restore_from_snapshot2(
        self,
        x_amz_target: XAmzTargetRestoreFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any
        changes made to the directory after the snapshot date are overwritten. This action returns as soon as the
        restore operation is initiated. You can monitor the progress of the restore operation by calling the
        DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes
        to Active, the restore operation is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_from_snapshot2(x_amz_target, request_options=request_options)
        )

    async def share_directory2(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another
        Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon
        Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed
        Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This
        shared directory contains the metadata to provide access to the directory within the directory owner account.
        The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter
        determines whether the specified directory can be shared between Amazon Web Services accounts inside the same
        Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with
        any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes
        parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory
        consumer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryAlreadySharedException;
                EntityDoesNotExistException; InvalidParameterException; InvalidTargetException; OrganizationsException;
                ShareLimitExceededException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.share_directory2(x_amz_target, request_options=request_options))

    async def unshare_directory2(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops the directory sharing between the directory owner and consumer accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryNotSharedException; EntityDoesNotExistException; InvalidTargetException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.unshare_directory2(x_amz_target, request_options=request_options))

    async def update_hybrid_ad(
        self, x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator
        account or modify self-managed instance settings. Updates are applied asynchronously. Use DescribeHybridADUpdate
        to monitor the progress of configuration changes. The InstanceIds must have a one-to-one correspondence with
        CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for
        instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. You must provide at least one update to
        UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ADAssessmentLimitExceededException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_hybrid_ad(x_amz_target, request_options=request_options))

    async def verify_trust2(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This
        action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.verify_trust2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_hybrid_ad(
        self, x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateHybridAdErrorBody]:
        """Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon
        Web Services. You must have a successful directory assessment using StartADAssessment to validate your
        environment compatibility before you use this operation. Updates are applied asynchronously. Use
        DescribeDirectories to monitor the progress of directory creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateHybridAD"),
            headers=[
                param[XAmzTargetCreateHybridAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_hybrid_ad_error_mapper,
            request_options=request_options,
        )

    def describe_hybrid_ad_update(
        self,
        x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeHybridAdUpdateErrorBody]:
        """Retrieves information about update activities for a hybrid directory. This operation provides details about
        configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeHybridADUpdate"),
            headers=[
                param[XAmzTargetDescribeHybridAdUpdateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_hybrid_ad_update_error_mapper,
            request_options=request_options,
        )

    def restore_from_snapshot2(
        self, x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreFromSnapshot2ErrorBody]:
        """Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any
        changes made to the directory after the snapshot date are overwritten. This action returns as soon as the
        restore operation is initiated. You can monitor the progress of the restore operation by calling the
        DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes
        to Active, the restore operation is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreFromSnapshot"),
            headers=[
                param[XAmzTargetRestoreFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_from_snapshot2_error_mapper,
            request_options=request_options,
        )

    def share_directory2(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ShareDirectory2ErrorBody]:
        """Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another
        Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon
        Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed
        Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This
        shared directory contains the metadata to provide access to the directory within the directory owner account.
        The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter
        determines whether the specified directory can be shared between Amazon Web Services accounts inside the same
        Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with
        any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes
        parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory
        consumer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ShareDirectory"),
            headers=[
                param[XAmzTargetShareDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=share_directory2_error_mapper,
            request_options=request_options,
        )

    def unshare_directory2(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnshareDirectory2ErrorBody]:
        """Stops the directory sharing between the directory owner and consumer accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnshareDirectory"),
            headers=[
                param[XAmzTargetUnshareDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unshare_directory2_error_mapper,
            request_options=request_options,
        )

    def update_hybrid_ad(
        self, x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateHybridAdErrorBody]:
        """Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator
        account or modify self-managed instance settings. Updates are applied asynchronously. Use DescribeHybridADUpdate
        to monitor the progress of configuration changes. The InstanceIds must have a one-to-one correspondence with
        CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for
        instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. You must provide at least one update to
        UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateHybridAD"),
            headers=[
                param[XAmzTargetUpdateHybridAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_hybrid_ad_error_mapper,
            request_options=request_options,
        )

    def verify_trust2(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyTrust2ErrorBody]:
        """Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This
        action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#VerifyTrust"),
            headers=[
                param[XAmzTargetVerifyTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_trust2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_hybrid_ad(
        self, x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateHybridAdErrorBody]:
        """Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon
        Web Services. You must have a successful directory assessment using StartADAssessment to validate your
        environment compatibility before you use this operation. Updates are applied asynchronously. Use
        DescribeDirectories to monitor the progress of directory creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateHybridAD"),
            headers=[
                param[XAmzTargetCreateHybridAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_hybrid_ad_error_mapper,
            request_options=request_options,
        )

    async def describe_hybrid_ad_update(
        self,
        x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeHybridAdUpdateErrorBody]:
        """Retrieves information about update activities for a hybrid directory. This operation provides details about
        configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeHybridADUpdate"),
            headers=[
                param[XAmzTargetDescribeHybridAdUpdateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_hybrid_ad_update_error_mapper,
            request_options=request_options,
        )

    async def restore_from_snapshot2(
        self,
        x_amz_target: XAmzTargetRestoreFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreFromSnapshot2ErrorBody]:
        """Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any
        changes made to the directory after the snapshot date are overwritten. This action returns as soon as the
        restore operation is initiated. You can monitor the progress of the restore operation by calling the
        DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes
        to Active, the restore operation is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreFromSnapshot"),
            headers=[
                param[XAmzTargetRestoreFromSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_from_snapshot2_error_mapper,
            request_options=request_options,
        )

    async def share_directory2(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ShareDirectory2ErrorBody]:
        """Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another
        Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon
        Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed
        Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This
        shared directory contains the metadata to provide access to the directory within the directory owner account.
        The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter
        determines whether the specified directory can be shared between Amazon Web Services accounts inside the same
        Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with
        any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes
        parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory
        consumer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ShareDirectory"),
            headers=[
                param[XAmzTargetShareDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=share_directory2_error_mapper,
            request_options=request_options,
        )

    async def unshare_directory2(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnshareDirectory2ErrorBody]:
        """Stops the directory sharing between the directory owner and consumer accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnshareDirectory"),
            headers=[
                param[XAmzTargetUnshareDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unshare_directory2_error_mapper,
            request_options=request_options,
        )

    async def update_hybrid_ad(
        self, x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateHybridAdErrorBody]:
        """Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator
        account or modify self-managed instance settings. Updates are applied asynchronously. Use DescribeHybridADUpdate
        to monitor the progress of configuration changes. The InstanceIds must have a one-to-one correspondence with
        CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for
        instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either
        [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with
        [i-10243420, i-10243410]. You must provide at least one update to
        UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateHybridAD"),
            headers=[
                param[XAmzTargetUpdateHybridAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_hybrid_ad_error_mapper,
            request_options=request_options,
        )

    async def verify_trust2(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyTrust2ErrorBody]:
        """Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This
        action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#VerifyTrust"),
            headers=[
                param[XAmzTargetVerifyTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_trust2_error_mapper,
            request_options=request_options,
        )
