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
from ..errors.accept_shared_directory_error import AcceptSharedDirectoryErrorBody, accept_shared_directory_error_mapper
from ..errors.add_ip_routes_error import AddIpRoutesErrorBody, add_ip_routes_error_mapper
from ..errors.add_region_error import AddRegionErrorBody, add_region_error_mapper
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.cancel_schema_extension_error import CancelSchemaExtensionErrorBody, cancel_schema_extension_error_mapper
from ..errors.connect_directory_error import ConnectDirectoryErrorBody, connect_directory_error_mapper
from ..errors.create_alias_error import CreateAliasErrorBody, create_alias_error_mapper
from ..errors.create_computer_error import CreateComputerErrorBody, create_computer_error_mapper
from ..errors.create_conditional_forwarder_error import (
    CreateConditionalForwarderErrorBody,
    create_conditional_forwarder_error_mapper,
)
from ..errors.create_directory_error import CreateDirectoryErrorBody, create_directory_error_mapper
from ..errors.create_log_subscription_error import CreateLogSubscriptionErrorBody, create_log_subscription_error_mapper
from ..errors.create_microsoft_ad_error import CreateMicrosoftAdErrorBody, create_microsoft_ad_error_mapper
from ..errors.create_snapshot_error import CreateSnapshotErrorBody, create_snapshot_error_mapper
from ..errors.create_trust_error import CreateTrustErrorBody, create_trust_error_mapper
from ..errors.delete_conditional_forwarder_error import (
    DeleteConditionalForwarderErrorBody,
    delete_conditional_forwarder_error_mapper,
)
from ..errors.delete_directory_error import DeleteDirectoryErrorBody, delete_directory_error_mapper
from ..errors.delete_log_subscription_error import DeleteLogSubscriptionErrorBody, delete_log_subscription_error_mapper
from ..errors.delete_snapshot_error import DeleteSnapshotErrorBody, delete_snapshot_error_mapper
from ..errors.delete_trust_error import DeleteTrustErrorBody, delete_trust_error_mapper
from ..errors.deregister_certificate_error import DeregisterCertificateErrorBody, deregister_certificate_error_mapper
from ..errors.deregister_event_topic_error import DeregisterEventTopicErrorBody, deregister_event_topic_error_mapper
from ..errors.describe_certificate_error import DescribeCertificateErrorBody, describe_certificate_error_mapper
from ..errors.describe_client_authentication_settings_error import (
    DescribeClientAuthenticationSettingsErrorBody,
    describe_client_authentication_settings_error_mapper,
)
from ..errors.describe_conditional_forwarders_error import (
    DescribeConditionalForwardersErrorBody,
    describe_conditional_forwarders_error_mapper,
)
from ..errors.describe_directories_error import DescribeDirectoriesErrorBody, describe_directories_error_mapper
from ..errors.describe_domain_controllers_error import (
    DescribeDomainControllersErrorBody,
    describe_domain_controllers_error_mapper,
)
from ..errors.describe_event_topics_error import DescribeEventTopicsErrorBody, describe_event_topics_error_mapper
from ..errors.describe_ldaps_settings_error import DescribeLdapsSettingsErrorBody, describe_ldaps_settings_error_mapper
from ..errors.describe_regions_error import DescribeRegionsErrorBody, describe_regions_error_mapper
from ..errors.describe_settings_error import DescribeSettingsErrorBody, describe_settings_error_mapper
from ..errors.describe_shared_directories_error import (
    DescribeSharedDirectoriesErrorBody,
    describe_shared_directories_error_mapper,
)
from ..errors.describe_snapshots_error import DescribeSnapshotsErrorBody, describe_snapshots_error_mapper
from ..errors.describe_trusts_error import DescribeTrustsErrorBody, describe_trusts_error_mapper
from ..errors.describe_update_directory_error import (
    DescribeUpdateDirectoryErrorBody,
    describe_update_directory_error_mapper,
)
from ..errors.disable_client_authentication_error import (
    DisableClientAuthenticationErrorBody,
    disable_client_authentication_error_mapper,
)
from ..errors.disable_ldaps_error import DisableLdapsErrorBody, disable_ldaps_error_mapper
from ..errors.disable_radius_error import DisableRadiusErrorBody, disable_radius_error_mapper
from ..errors.disable_sso_error import DisableSsoErrorBody, disable_sso_error_mapper
from ..errors.enable_client_authentication_error import (
    EnableClientAuthenticationErrorBody,
    enable_client_authentication_error_mapper,
)
from ..errors.enable_ldaps_error import EnableLdapsErrorBody, enable_ldaps_error_mapper
from ..errors.enable_radius_error import EnableRadiusErrorBody, enable_radius_error_mapper
from ..errors.enable_sso_error import EnableSsoErrorBody, enable_sso_error_mapper
from ..errors.get_directory_limits_error import GetDirectoryLimitsErrorBody, get_directory_limits_error_mapper
from ..errors.get_snapshot_limits_error import GetSnapshotLimitsErrorBody, get_snapshot_limits_error_mapper
from ..errors.list_certificates_error import ListCertificatesErrorBody, list_certificates_error_mapper
from ..errors.list_ip_routes_error import ListIpRoutesErrorBody, list_ip_routes_error_mapper
from ..errors.list_log_subscriptions_error import ListLogSubscriptionsErrorBody, list_log_subscriptions_error_mapper
from ..errors.list_schema_extensions_error import ListSchemaExtensionsErrorBody, list_schema_extensions_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.register_certificate_error import RegisterCertificateErrorBody, register_certificate_error_mapper
from ..errors.register_event_topic_error import RegisterEventTopicErrorBody, register_event_topic_error_mapper
from ..errors.reject_shared_directory_error import RejectSharedDirectoryErrorBody, reject_shared_directory_error_mapper
from ..errors.remove_ip_routes_error import RemoveIpRoutesErrorBody, remove_ip_routes_error_mapper
from ..errors.remove_region_error import RemoveRegionErrorBody, remove_region_error_mapper
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..errors.reset_user_password_error import ResetUserPasswordErrorBody, reset_user_password_error_mapper
from ..errors.restore_from_snapshot_error import RestoreFromSnapshotErrorBody, restore_from_snapshot_error_mapper
from ..errors.share_directory_error import ShareDirectoryErrorBody, share_directory_error_mapper
from ..errors.start_schema_extension_error import StartSchemaExtensionErrorBody, start_schema_extension_error_mapper
from ..errors.unshare_directory_error import UnshareDirectoryErrorBody, unshare_directory_error_mapper
from ..errors.update_conditional_forwarder_error import (
    UpdateConditionalForwarderErrorBody,
    update_conditional_forwarder_error_mapper,
)
from ..errors.update_directory_setup_error import UpdateDirectorySetupErrorBody, update_directory_setup_error_mapper
from ..errors.update_number_of_domain_controllers_error import (
    UpdateNumberOfDomainControllersErrorBody,
    update_number_of_domain_controllers_error_mapper,
)
from ..errors.update_radius_error import UpdateRadiusErrorBody, update_radius_error_mapper
from ..errors.update_settings_error import UpdateSettingsErrorBody, update_settings_error_mapper
from ..errors.update_trust_error import UpdateTrustErrorBody, update_trust_error_mapper
from ..errors.verify_trust_error import VerifyTrustErrorBody, verify_trust_error_mapper
from ..models.enums.x_amz_target_add_ip_routes import XAmzTargetAddIpRoutesOrStr
from ..models.enums.x_amz_target_add_region import XAmzTargetAddRegionOrStr
from ..models.enums.x_amz_target_add_tags_to_resource import XAmzTargetAddTagsToResourceOrStr
from ..models.enums.x_amz_target_aws_directory_service_aws_directory_service_api import (
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
)
from ..models.enums.x_amz_target_cancel_schema_extension import XAmzTargetCancelSchemaExtensionOrStr
from ..models.enums.x_amz_target_connect_directory import XAmzTargetConnectDirectoryOrStr
from ..models.enums.x_amz_target_create_alias import XAmzTargetCreateAliasOrStr
from ..models.enums.x_amz_target_create_computer import XAmzTargetCreateComputerOrStr
from ..models.enums.x_amz_target_create_conditional_forwarder import XAmzTargetCreateConditionalForwarderOrStr
from ..models.enums.x_amz_target_create_directory import XAmzTargetCreateDirectoryOrStr
from ..models.enums.x_amz_target_create_log_subscription import XAmzTargetCreateLogSubscriptionOrStr
from ..models.enums.x_amz_target_create_microsoft_ad import XAmzTargetCreateMicrosoftAdOrStr
from ..models.enums.x_amz_target_create_snapshot import XAmzTargetCreateSnapshotOrStr
from ..models.enums.x_amz_target_create_trust import XAmzTargetCreateTrustOrStr
from ..models.enums.x_amz_target_delete_conditional_forwarder import XAmzTargetDeleteConditionalForwarderOrStr
from ..models.enums.x_amz_target_delete_directory import XAmzTargetDeleteDirectoryOrStr
from ..models.enums.x_amz_target_delete_log_subscription import XAmzTargetDeleteLogSubscriptionOrStr
from ..models.enums.x_amz_target_delete_snapshot import XAmzTargetDeleteSnapshotOrStr
from ..models.enums.x_amz_target_delete_trust import XAmzTargetDeleteTrustOrStr
from ..models.enums.x_amz_target_deregister_certificate import XAmzTargetDeregisterCertificateOrStr
from ..models.enums.x_amz_target_deregister_event_topic import XAmzTargetDeregisterEventTopicOrStr
from ..models.enums.x_amz_target_describe_certificate import XAmzTargetDescribeCertificateOrStr
from ..models.enums.x_amz_target_describe_client_authentication_settings import (
    XAmzTargetDescribeClientAuthenticationSettingsOrStr,
)
from ..models.enums.x_amz_target_describe_conditional_forwarders import XAmzTargetDescribeConditionalForwardersOrStr
from ..models.enums.x_amz_target_describe_directories import XAmzTargetDescribeDirectoriesOrStr
from ..models.enums.x_amz_target_describe_domain_controllers import XAmzTargetDescribeDomainControllersOrStr
from ..models.enums.x_amz_target_describe_event_topics import XAmzTargetDescribeEventTopicsOrStr
from ..models.enums.x_amz_target_describe_ldaps_settings import XAmzTargetDescribeLdapsSettingsOrStr
from ..models.enums.x_amz_target_describe_regions import XAmzTargetDescribeRegionsOrStr
from ..models.enums.x_amz_target_describe_settings import XAmzTargetDescribeSettingsOrStr
from ..models.enums.x_amz_target_describe_shared_directories import XAmzTargetDescribeSharedDirectoriesOrStr
from ..models.enums.x_amz_target_describe_snapshots import XAmzTargetDescribeSnapshotsOrStr
from ..models.enums.x_amz_target_describe_trusts import XAmzTargetDescribeTrustsOrStr
from ..models.enums.x_amz_target_describe_update_directory import XAmzTargetDescribeUpdateDirectoryOrStr
from ..models.enums.x_amz_target_disable_client_authentication import XAmzTargetDisableClientAuthenticationOrStr
from ..models.enums.x_amz_target_disable_ldaps import XAmzTargetDisableLdapsOrStr
from ..models.enums.x_amz_target_disable_radius import XAmzTargetDisableRadiusOrStr
from ..models.enums.x_amz_target_disable_sso import XAmzTargetDisableSsoOrStr
from ..models.enums.x_amz_target_enable_client_authentication import XAmzTargetEnableClientAuthenticationOrStr
from ..models.enums.x_amz_target_enable_ldaps import XAmzTargetEnableLdapsOrStr
from ..models.enums.x_amz_target_enable_radius import XAmzTargetEnableRadiusOrStr
from ..models.enums.x_amz_target_enable_sso import XAmzTargetEnableSsoOrStr
from ..models.enums.x_amz_target_get_directory_limits import XAmzTargetGetDirectoryLimitsOrStr
from ..models.enums.x_amz_target_get_snapshot_limits import XAmzTargetGetSnapshotLimitsOrStr
from ..models.enums.x_amz_target_list_certificates import XAmzTargetListCertificatesOrStr
from ..models.enums.x_amz_target_list_ip_routes import XAmzTargetListIpRoutesOrStr
from ..models.enums.x_amz_target_list_log_subscriptions import XAmzTargetListLogSubscriptionsOrStr
from ..models.enums.x_amz_target_list_schema_extensions import XAmzTargetListSchemaExtensionsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_register_certificate import XAmzTargetRegisterCertificateOrStr
from ..models.enums.x_amz_target_register_event_topic import XAmzTargetRegisterEventTopicOrStr
from ..models.enums.x_amz_target_reject_shared_directory import XAmzTargetRejectSharedDirectoryOrStr
from ..models.enums.x_amz_target_remove_ip_routes import XAmzTargetRemoveIpRoutesOrStr
from ..models.enums.x_amz_target_remove_region import XAmzTargetRemoveRegionOrStr
from ..models.enums.x_amz_target_remove_tags_from_resource import XAmzTargetRemoveTagsFromResourceOrStr
from ..models.enums.x_amz_target_reset_user_password import XAmzTargetResetUserPasswordOrStr
from ..models.enums.x_amz_target_restore_from_snapshot import XAmzTargetRestoreFromSnapshotOrStr
from ..models.enums.x_amz_target_share_directory import XAmzTargetShareDirectoryOrStr
from ..models.enums.x_amz_target_start_schema_extension import XAmzTargetStartSchemaExtensionOrStr
from ..models.enums.x_amz_target_unshare_directory import XAmzTargetUnshareDirectoryOrStr
from ..models.enums.x_amz_target_update_conditional_forwarder import XAmzTargetUpdateConditionalForwarderOrStr
from ..models.enums.x_amz_target_update_directory_setup import XAmzTargetUpdateDirectorySetupOrStr
from ..models.enums.x_amz_target_update_number_of_domain_controllers import (
    XAmzTargetUpdateNumberOfDomainControllersOrStr,
)
from ..models.enums.x_amz_target_update_radius import XAmzTargetUpdateRadiusOrStr
from ..models.enums.x_amz_target_update_settings import XAmzTargetUpdateSettingsOrStr
from ..models.enums.x_amz_target_update_trust import XAmzTargetUpdateTrustOrStr
from ..models.enums.x_amz_target_verify_trust import XAmzTargetVerifyTrustOrStr
from ..server.server import Server


class AwsDirectoryService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsDirectoryServiceWithRawResponse(client, server, auth)

    def accept_shared_directory(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryAlreadySharedException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_shared_directory(x_amz_target, request_options=request_options))

    def add_ip_routes(
        self, x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR
        address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds
        this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from
        your Microsoft AD on Amazon Web Services to a peer VPC. Before you call AddIpRoutes, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the AddIpRoutes operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException; IpRouteLimitExceededException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_ip_routes(x_amz_target, request_options=request_options))

    def add_region(
        self, x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds two domain controllers in the specified Region for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryAlreadyInRegionException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; RegionLimitExceededException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_region(x_amz_target, request_options=request_options))

    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetAddTagsToResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException; TagLimitExceededException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    def cancel_schema_extension(
        self, x_amz_target: XAmzTargetCancelSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started
        replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled
        during any of the following states; Initializing, CreatingSnapshot, and UpdatingSchema.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_schema_extension(x_amz_target, request_options=request_options))

    def connect_directory(
        self, x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an AD Connector to connect to a self-managed directory. Before you call ConnectDirectory, ensure that
        all of the required permissions have been explicitly granted through a policy. For details about what
        permissions are required to run the ConnectDirectory operation, see Directory Service API Permissions: Actions,
        Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.connect_directory(x_amz_target, request_options=request_options))

    def create_alias(
        self, x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the
        access URL for the directory, such as http://.awsapps.com. After an alias has been created, it cannot be deleted
        or reused, so this operation should only be used when absolutely necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_alias(x_amz_target, request_options=request_options))

    def create_computer(
        self, x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Active Directory computer object in the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; DirectoryUnavailableException;
                EntityAlreadyExistsException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_computer(x_amz_target, request_options=request_options))

    def create_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetCreateConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders
        are required in order to set up a trust relationship with another domain. The conditional forwarder points to
        the trusted domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    def create_directory(
        self, x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Simple AD directory. For more information, see Simple Active Directory in the Directory Service
        Admin Guide. Before you call CreateDirectory, ensure that all of the required permissions have been explicitly
        granted through a policy. For details about what permissions are required to run the CreateDirectory operation,
        see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_directory(x_amz_target, request_options=request_options))

    def create_log_subscription(
        self, x_amz_target: XAmzTargetCreateLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a subscription to forward real-time Directory Service domain controller security logs to the
        specified Amazon CloudWatch log group in your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InsufficientPermissionsException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_log_subscription(x_amz_target, request_options=request_options))

    def create_microsoft_ad(
        self, x_amz_target: XAmzTargetCreateMicrosoftAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see Managed
        Microsoft AD in the Directory Service Admin Guide. Before you call CreateMicrosoftAD, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the CreateMicrosoftAD operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_microsoft_ad(x_amz_target, request_options=request_options))

    def create_snapshot(
        self, x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. You cannot take
        snapshots of AD Connector directories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                SnapshotLimitExceededException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_snapshot(x_amz_target, request_options=request_options))

    def create_trust(
        self, x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example,
        you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft
        Active Directory. This would allow you to provide users and groups access to resources in either domain, with a
        single set of credentials. This action initiates the creation of the Amazon Web Services side of a trust
        relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest
        trust or an external trust.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_trust(x_amz_target, request_options=request_options))

    def delete_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    def delete_directory(
        self, x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Directory Service directory. Before you call DeleteDirectory, ensure that all of the required
        permissions have been explicitly granted through a policy. For details about what permissions are required to
        run the DeleteDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_directory(x_amz_target, request_options=request_options))

    def delete_log_subscription(
        self, x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified log subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_log_subscription(x_amz_target, request_options=request_options))

    def delete_snapshot(
        self, x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a directory snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_snapshot(x_amz_target, request_options=request_options))

    def delete_trust(
        self, x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_trust(x_amz_target, request_options=request_options))

    def deregister_certificate(
        self, x_amz_target: XAmzTargetDeregisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes from the system the certificate that was registered for secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateDoesNotExistException; CertificateInUseException; ClientException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deregister_certificate(x_amz_target, request_options=request_options))

    def deregister_event_topic(
        self, x_amz_target: XAmzTargetDeregisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified directory as a publisher to the specified Amazon SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.deregister_event_topic(x_amz_target, request_options=request_options))

    def describe_certificate(
        self, x_amz_target: XAmzTargetDescribeCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays information about the certificate registered for secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateDoesNotExistException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_certificate(x_amz_target, request_options=request_options))

    def describe_client_authentication_settings(
        self,
        x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the type of client authentication for the specified directory, if the type is
        specified. If no type is specified, information about all client authentication types that are supported for the
        specified directory is retrieved. Currently, only SmartCard is supported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_client_authentication_settings(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_conditional_forwarders(
        self,
        x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains information about the conditional forwarders for this account. If no input parameters are provided
        for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_conditional_forwarders(x_amz_target, request_options=request_options)
        )

    def describe_directories(
        self, x_amz_target: XAmzTargetDescribeDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains information about the directories that belong to this account. You can retrieve information about
        specific directories by passing the directory identifiers in the DirectoryIds parameter. Otherwise, all
        directories that belong to the current account are returned. This operation supports pagination with the use of
        the NextToken request and response parameters. If more results are available, the
        DescribeDirectoriesResult.NextToken member contains a token that you pass in the next call to
        DescribeDirectories to retrieve the next set of items. You can also specify a maximum number of return results
        with the Limit parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_directories(x_amz_target, request_options=request_options))

    def describe_domain_controllers(
        self,
        x_amz_target: XAmzTargetDescribeDomainControllersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information about any domain controllers in your directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_domain_controllers(x_amz_target, request_options=request_options)
        )

    def describe_event_topics(
        self, x_amz_target: XAmzTargetDescribeEventTopicsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains information about which Amazon SNS topics receive status messages from the specified directory. If no
        input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations
        in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_topics(x_amz_target, request_options=request_options))

    def describe_ldaps_settings(
        self, x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the status of LDAP security for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ldaps_settings(x_amz_target, request_options=request_options))

    def describe_regions(
        self, x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about the Regions that are configured for multi-Region replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_regions(x_amz_target, request_options=request_options))

    def describe_settings(
        self, x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_settings(x_amz_target, request_options=request_options))

    def describe_shared_directories(
        self,
        x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the shared directories in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_shared_directories(x_amz_target, request_options=request_options)
        )

    def describe_snapshots(
        self, x_amz_target: XAmzTargetDescribeSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains information about the directory snapshots that belong to this account. This operation supports
        pagination with the use of the NextToken request and response parameters. If more results are available, the
        DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to
        retrieve the next set of items. You can also specify a maximum number of return results with the Limit
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_snapshots(x_amz_target, request_options=request_options))

    def describe_trusts(
        self, x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains information about the trust relationships for this account. If no input parameters are provided, such
        as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_trusts(x_amz_target, request_options=request_options))

    def describe_update_directory(
        self,
        x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the updates of a directory for a particular update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_update_directory(x_amz_target, request_options=request_options))

    def disable_client_authentication(
        self,
        x_amz_target: XAmzTargetDisableClientAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                InvalidClientAuthStatusException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_client_authentication(x_amz_target, request_options=request_options)
        )

    def disable_ldaps(
        self, x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates LDAP secure calls for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                InvalidLDAPSStatusException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_ldaps(x_amz_target, request_options=request_options))

    def disable_radius(
        self, x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS)
        server for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_radius(x_amz_target, request_options=request_options))

    def disable_sso(
        self, x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables single-sign on for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; EntityDoesNotExistException;
                InsufficientPermissionsException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_sso(x_amz_target, request_options=request_options))

    def enable_client_authentication(
        self,
        x_amz_target: XAmzTargetEnableClientAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                InvalidClientAuthStatusException; NoAvailableCertificateException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_client_authentication(x_amz_target, request_options=request_options)
        )

    def enable_ldaps(
        self, x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Activates the switch for the specific directory to always use LDAP secure calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                InvalidLDAPSStatusException; InvalidParameterException; NoAvailableCertificateException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_ldaps(x_amz_target, request_options=request_options))

    def enable_radius(
        self, x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server
        for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_radius(x_amz_target, request_options=request_options))

    def enable_sso(
        self, x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain
        Amazon Web Services services from a computer joined to the directory without having to enter their credentials
        separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; EntityDoesNotExistException;
                InsufficientPermissionsException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_sso(x_amz_target, request_options=request_options))

    def get_directory_limits(
        self, x_amz_target: XAmzTargetGetDirectoryLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains directory limit information for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_directory_limits(x_amz_target, request_options=request_options))

    def get_snapshot_limits(
        self, x_amz_target: XAmzTargetGetSnapshotLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Obtains the manual snapshot limits for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_snapshot_limits(x_amz_target, request_options=request_options))

    def list_certificates(
        self, x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """For the specified directory, lists all the certificates registered for a secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_certificates(x_amz_target, request_options=request_options))

    def list_ip_routes(
        self, x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the address blocks that you have added to a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_ip_routes(x_amz_target, request_options=request_options))

    def list_log_subscriptions(
        self, x_amz_target: XAmzTargetListLogSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the active log subscriptions for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_log_subscriptions(x_amz_target, request_options=request_options))

    def list_schema_extensions(
        self, x_amz_target: XAmzTargetListSchemaExtensionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all schema extensions applied to a Microsoft AD Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_schema_extensions(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all tags on a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def register_certificate(
        self, x_amz_target: XAmzTargetRegisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Registers a certificate for a secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateAlreadyExistsException; CertificateLimitExceededException; ClientException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; InvalidCertificateException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_certificate(x_amz_target, request_options=request_options))

    def register_event_topic(
        self, x_amz_target: XAmzTargetRegisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the
        specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory
        changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You
        also receive a notification when the directory returns to an Active status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.register_event_topic(x_amz_target, request_options=request_options))

    def reject_shared_directory(
        self, x_amz_target: XAmzTargetRejectSharedDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Rejects a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryAlreadySharedException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reject_shared_directory(x_amz_target, request_options=request_options))

    def remove_ip_routes(
        self, x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes IP address blocks from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_ip_routes(x_amz_target, request_options=request_options))

    def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops all replication and removes the domain controllers from the specified Region. You cannot remove the
        primary Region with this operation. Instead, use the DeleteDirectory API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_region(x_amz_target, request_options=request_options))

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes tags from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options))

    def reset_user_password(
        self, x_amz_target: XAmzTargetResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will
        become enabled and can be authenticated following the API call. You can reset the password for any user in your
        directory with the following exceptions: For Simple AD, you cannot reset the password for any user that is a
        member of either the Domain Admins or Enterprise Admins group except for the administrator user. For Managed
        Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you
        typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web
        Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see
        What Gets Created in the Directory Service Administration Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidPasswordException; UnsupportedOperationException; UserDoesNotExistException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_user_password(x_amz_target, request_options=request_options))

    def restore_from_snapshot(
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
        return unwrap(self._with_raw_response.restore_from_snapshot(x_amz_target, request_options=request_options))

    def share_directory(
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
        return unwrap(self._with_raw_response.share_directory(x_amz_target, request_options=request_options))

    def start_schema_extension(
        self, x_amz_target: XAmzTargetStartSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Applies a schema extension to a Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; SnapshotLimitExceededException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_schema_extension(x_amz_target, request_options=request_options))

    def unshare_directory(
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
        return unwrap(self._with_raw_response.unshare_directory(x_amz_target, request_options=request_options))

    def update_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    def update_directory_setup(
        self, x_amz_target: XAmzTargetUpdateDirectorySetupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates directory configuration for the specified update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; InvalidParameterException;
                SnapshotLimitExceededException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_directory_setup(x_amz_target, request_options=request_options))

    def update_number_of_domain_controllers(
        self,
        x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes domain controllers to or from the directory. Based on the difference between current value
        and new value (provided through this API call), domain controllers will be added or removed. It may take up to
        45 minutes for any new domain controllers to become fully active once the requested number of domain controllers
        is updated. During this time, you cannot make another update request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; DomainControllerLimitExceededException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_number_of_domain_controllers(x_amz_target, request_options=request_options)
        )

    def update_radius(
        self, x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or
        Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.update_radius(x_amz_target, request_options=request_options))

    def update_settings(
        self, x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                IncompatibleSettingsException; InvalidParameterException; UnsupportedOperationException;
                UnsupportedSettingsException ServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_settings(x_amz_target, request_options=request_options))

    def update_trust(
        self, x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active
        Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.update_trust(x_amz_target, request_options=request_options))

    def verify_trust(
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
        return unwrap(self._with_raw_response.verify_trust(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsDirectoryServiceWithRawResponse:
        return self._with_raw_response


class AsyncAwsDirectoryService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsDirectoryServiceWithRawResponse(client, server, auth)

    async def accept_shared_directory(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryAlreadySharedException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_shared_directory(x_amz_target, request_options=request_options)
        )

    async def add_ip_routes(
        self, x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR
        address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds
        this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from
        your Microsoft AD on Amazon Web Services to a peer VPC. Before you call AddIpRoutes, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the AddIpRoutes operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException; IpRouteLimitExceededException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_ip_routes(x_amz_target, request_options=request_options))

    async def add_region(
        self, x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds two domain controllers in the specified Region for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryAlreadyInRegionException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; RegionLimitExceededException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_region(x_amz_target, request_options=request_options))

    async def add_tags_to_resource(
        self,
        x_amz_target: XAmzTargetAddTagsToResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException; TagLimitExceededException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    async def cancel_schema_extension(
        self,
        x_amz_target: XAmzTargetCancelSchemaExtensionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started
        replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled
        during any of the following states; Initializing, CreatingSnapshot, and UpdatingSchema.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_schema_extension(x_amz_target, request_options=request_options)
        )

    async def connect_directory(
        self, x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an AD Connector to connect to a self-managed directory. Before you call ConnectDirectory, ensure that
        all of the required permissions have been explicitly granted through a policy. For details about what
        permissions are required to run the ConnectDirectory operation, see Directory Service API Permissions: Actions,
        Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.connect_directory(x_amz_target, request_options=request_options))

    async def create_alias(
        self, x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the
        access URL for the directory, such as http://.awsapps.com. After an alias has been created, it cannot be deleted
        or reused, so this operation should only be used when absolutely necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_alias(x_amz_target, request_options=request_options))

    async def create_computer(
        self, x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Active Directory computer object in the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; DirectoryUnavailableException;
                EntityAlreadyExistsException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_computer(x_amz_target, request_options=request_options))

    async def create_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetCreateConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders
        are required in order to set up a trust relationship with another domain. The conditional forwarder points to
        the trusted domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityAlreadyExistsException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    async def create_directory(
        self, x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a Simple AD directory. For more information, see Simple Active Directory in the Directory Service
        Admin Guide. Before you call CreateDirectory, ensure that all of the required permissions have been explicitly
        granted through a policy. For details about what permissions are required to run the CreateDirectory operation,
        see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_directory(x_amz_target, request_options=request_options))

    async def create_log_subscription(
        self,
        x_amz_target: XAmzTargetCreateLogSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subscription to forward real-time Directory Service domain controller security logs to the
        specified Amazon CloudWatch log group in your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InsufficientPermissionsException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_log_subscription(x_amz_target, request_options=request_options)
        )

    async def create_microsoft_ad(
        self,
        x_amz_target: XAmzTargetCreateMicrosoftAdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see Managed
        Microsoft AD in the Directory Service Admin Guide. Before you call CreateMicrosoftAD, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the CreateMicrosoftAD operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryLimitExceededException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_microsoft_ad(x_amz_target, request_options=request_options))

    async def create_snapshot(
        self, x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. You cannot take
        snapshots of AD Connector directories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                SnapshotLimitExceededException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_snapshot(x_amz_target, request_options=request_options))

    async def create_trust(
        self, x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example,
        you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft
        Active Directory. This would allow you to provide users and groups access to resources in either domain, with a
        single set of credentials. This action initiates the creation of the Amazon Web Services side of a trust
        relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest
        trust or an external trust.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_trust(x_amz_target, request_options=request_options))

    async def delete_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    async def delete_directory(
        self, x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Directory Service directory. Before you call DeleteDirectory, ensure that all of the required
        permissions have been explicitly granted through a policy. For details about what permissions are required to
        run the DeleteDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_directory(x_amz_target, request_options=request_options))

    async def delete_log_subscription(
        self,
        x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified log subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_log_subscription(x_amz_target, request_options=request_options)
        )

    async def delete_snapshot(
        self, x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a directory snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_snapshot(x_amz_target, request_options=request_options))

    async def delete_trust(
        self, x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_trust(x_amz_target, request_options=request_options))

    async def deregister_certificate(
        self,
        x_amz_target: XAmzTargetDeregisterCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes from the system the certificate that was registered for secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateDoesNotExistException; CertificateInUseException; ClientException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_certificate(x_amz_target, request_options=request_options)
        )

    async def deregister_event_topic(
        self,
        x_amz_target: XAmzTargetDeregisterEventTopicOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified directory as a publisher to the specified Amazon SNS topic.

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
            await self._with_raw_response.deregister_event_topic(x_amz_target, request_options=request_options)
        )

    async def describe_certificate(
        self,
        x_amz_target: XAmzTargetDescribeCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays information about the certificate registered for secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateDoesNotExistException; ClientException; DirectoryDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_certificate(x_amz_target, request_options=request_options))

    async def describe_client_authentication_settings(
        self,
        x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the type of client authentication for the specified directory, if the type is
        specified. If no type is specified, information about all client authentication types that are supported for the
        specified directory is retrieved. Currently, only SmartCard is supported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidParameterException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_client_authentication_settings(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_conditional_forwarders(
        self,
        x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains information about the conditional forwarders for this account. If no input parameters are provided
        for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_conditional_forwarders(x_amz_target, request_options=request_options)
        )

    async def describe_directories(
        self,
        x_amz_target: XAmzTargetDescribeDirectoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains information about the directories that belong to this account. You can retrieve information about
        specific directories by passing the directory identifiers in the DirectoryIds parameter. Otherwise, all
        directories that belong to the current account are returned. This operation supports pagination with the use of
        the NextToken request and response parameters. If more results are available, the
        DescribeDirectoriesResult.NextToken member contains a token that you pass in the next call to
        DescribeDirectories to retrieve the next set of items. You can also specify a maximum number of return results
        with the Limit parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_directories(x_amz_target, request_options=request_options))

    async def describe_domain_controllers(
        self,
        x_amz_target: XAmzTargetDescribeDomainControllersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information about any domain controllers in your directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_controllers(x_amz_target, request_options=request_options)
        )

    async def describe_event_topics(
        self,
        x_amz_target: XAmzTargetDescribeEventTopicsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains information about which Amazon SNS topics receive status messages from the specified directory. If no
        input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations
        in the account.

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
            await self._with_raw_response.describe_event_topics(x_amz_target, request_options=request_options)
        )

    async def describe_ldaps_settings(
        self,
        x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of LDAP security for the specified directory.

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
            await self._with_raw_response.describe_ldaps_settings(x_amz_target, request_options=request_options)
        )

    async def describe_regions(
        self, x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about the Regions that are configured for multi-Region replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_regions(x_amz_target, request_options=request_options))

    async def describe_settings(
        self, x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_settings(x_amz_target, request_options=request_options))

    async def describe_shared_directories(
        self,
        x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the shared directories in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_shared_directories(x_amz_target, request_options=request_options)
        )

    async def describe_snapshots(
        self,
        x_amz_target: XAmzTargetDescribeSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains information about the directory snapshots that belong to this account. This operation supports
        pagination with the use of the NextToken request and response parameters. If more results are available, the
        DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to
        retrieve the next set of items. You can also specify a maximum number of return results with the Limit
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_snapshots(x_amz_target, request_options=request_options))

    async def describe_trusts(
        self, x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Obtains information about the trust relationships for this account. If no input parameters are provided, such
        as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_trusts(x_amz_target, request_options=request_options))

    async def describe_update_directory(
        self,
        x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the updates of a directory for a particular update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_update_directory(x_amz_target, request_options=request_options)
        )

    async def disable_client_authentication(
        self,
        x_amz_target: XAmzTargetDisableClientAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                InvalidClientAuthStatusException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_client_authentication(x_amz_target, request_options=request_options)
        )

    async def disable_ldaps(
        self, x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates LDAP secure calls for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                InvalidLDAPSStatusException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_ldaps(x_amz_target, request_options=request_options))

    async def disable_radius(
        self, x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS)
        server for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_radius(x_amz_target, request_options=request_options))

    async def disable_sso(
        self, x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disables single-sign on for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; EntityDoesNotExistException;
                InsufficientPermissionsException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_sso(x_amz_target, request_options=request_options))

    async def enable_client_authentication(
        self,
        x_amz_target: XAmzTargetEnableClientAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                InvalidClientAuthStatusException; NoAvailableCertificateException; UnsupportedOperationException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_client_authentication(x_amz_target, request_options=request_options)
        )

    async def enable_ldaps(
        self, x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Activates the switch for the specific directory to always use LDAP secure calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                InvalidLDAPSStatusException; InvalidParameterException; NoAvailableCertificateException;
                UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_ldaps(x_amz_target, request_options=request_options))

    async def enable_radius(
        self, x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server
        for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityAlreadyExistsException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_radius(x_amz_target, request_options=request_options))

    async def enable_sso(
        self, x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain
        Amazon Web Services services from a computer joined to the directory without having to enter their credentials
        separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthenticationFailedException; ClientException; EntityDoesNotExistException;
                InsufficientPermissionsException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_sso(x_amz_target, request_options=request_options))

    async def get_directory_limits(
        self,
        x_amz_target: XAmzTargetGetDirectoryLimitsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains directory limit information for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_directory_limits(x_amz_target, request_options=request_options))

    async def get_snapshot_limits(
        self,
        x_amz_target: XAmzTargetGetSnapshotLimitsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains the manual snapshot limits for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_snapshot_limits(x_amz_target, request_options=request_options))

    async def list_certificates(
        self, x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """For the specified directory, lists all the certificates registered for a secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; InvalidNextTokenException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_certificates(x_amz_target, request_options=request_options))

    async def list_ip_routes(
        self, x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the address blocks that you have added to a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_ip_routes(x_amz_target, request_options=request_options))

    async def list_log_subscriptions(
        self,
        x_amz_target: XAmzTargetListLogSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the active log subscriptions for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException ServiceException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_log_subscriptions(x_amz_target, request_options=request_options)
        )

    async def list_schema_extensions(
        self,
        x_amz_target: XAmzTargetListSchemaExtensionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all schema extensions applied to a Microsoft AD Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException ServiceException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_schema_extensions(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags on a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidNextTokenException; InvalidParameterException
                ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def register_certificate(
        self,
        x_amz_target: XAmzTargetRegisterCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a certificate for a secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateAlreadyExistsException; CertificateLimitExceededException; ClientException;
                DirectoryDoesNotExistException; DirectoryUnavailableException; InvalidCertificateException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_certificate(x_amz_target, request_options=request_options))

    async def register_event_topic(
        self,
        x_amz_target: XAmzTargetRegisterEventTopicOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the
        specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory
        changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You
        also receive a notification when the directory returns to an Active status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.register_event_topic(x_amz_target, request_options=request_options))

    async def reject_shared_directory(
        self,
        x_amz_target: XAmzTargetRejectSharedDirectoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryAlreadySharedException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_shared_directory(x_amz_target, request_options=request_options)
        )

    async def remove_ip_routes(
        self, x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes IP address blocks from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_ip_routes(x_amz_target, request_options=request_options))

    async def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops all replication and removes the domain controllers from the specified Region. You cannot remove the
        primary Region with this operation. Instead, use the DeleteDirectory API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryUnavailableException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_region(x_amz_target, request_options=request_options))

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes tags from a directory.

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
            await self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options)
        )

    async def reset_user_password(
        self,
        x_amz_target: XAmzTargetResetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will
        become enabled and can be authenticated following the API call. You can reset the password for any user in your
        directory with the following exceptions: For Simple AD, you cannot reset the password for any user that is a
        member of either the Domain Admins or Enterprise Admins group except for the administrator user. For Managed
        Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you
        typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web
        Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see
        What Gets Created in the Directory Service Administration Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidPasswordException; UnsupportedOperationException; UserDoesNotExistException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_user_password(x_amz_target, request_options=request_options))

    async def restore_from_snapshot(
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
            await self._with_raw_response.restore_from_snapshot(x_amz_target, request_options=request_options)
        )

    async def share_directory(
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
        return unwrap(await self._with_raw_response.share_directory(x_amz_target, request_options=request_options))

    async def start_schema_extension(
        self,
        x_amz_target: XAmzTargetStartSchemaExtensionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a schema extension to a Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; SnapshotLimitExceededException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_schema_extension(x_amz_target, request_options=request_options)
        )

    async def unshare_directory(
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
        return unwrap(await self._with_raw_response.unshare_directory(x_amz_target, request_options=request_options))

    async def update_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; EntityDoesNotExistException;
                InvalidParameterException; UnsupportedOperationException ServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_conditional_forwarder(x_amz_target, request_options=request_options)
        )

    async def update_directory_setup(
        self,
        x_amz_target: XAmzTargetUpdateDirectorySetupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates directory configuration for the specified update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ClientException; DirectoryDoesNotExistException;
                DirectoryInDesiredStateException; DirectoryUnavailableException; InvalidParameterException;
                SnapshotLimitExceededException; UnsupportedOperationException ServiceException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_directory_setup(x_amz_target, request_options=request_options)
        )

    async def update_number_of_domain_controllers(
        self,
        x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes domain controllers to or from the directory. Based on the difference between current value
        and new value (provided through this API call), domain controllers will be added or removed. It may take up to
        45 minutes for any new domain controllers to become fully active once the requested number of domain controllers
        is updated. During this time, you cannot make another update request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryUnavailableException; DomainControllerLimitExceededException;
                EntityDoesNotExistException; InvalidParameterException; UnsupportedOperationException ServiceException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_number_of_domain_controllers(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_radius(
        self, x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or
        Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.update_radius(x_amz_target, request_options=request_options))

    async def update_settings(
        self, x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; DirectoryDoesNotExistException; DirectoryUnavailableException;
                IncompatibleSettingsException; InvalidParameterException; UnsupportedOperationException;
                UnsupportedSettingsException ServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_settings(x_amz_target, request_options=request_options))

    async def update_trust(
        self, x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active
        Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException; EntityDoesNotExistException; InvalidParameterException ServiceException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.update_trust(x_amz_target, request_options=request_options))

    async def verify_trust(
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
        return unwrap(await self._with_raw_response.verify_trust(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAwsDirectoryServiceWithRawResponse:
        return self._with_raw_response


class AwsDirectoryServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_shared_directory(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptSharedDirectoryErrorBody]:
        """Accepts a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptSharedDirectory"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=accept_shared_directory_error_mapper,
            request_options=request_options,
        )

    def add_ip_routes(
        self, x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddIpRoutesErrorBody]:
        """If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR
        address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds
        this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from
        your Microsoft AD on Amazon Web Services to a peer VPC. Before you call AddIpRoutes, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the AddIpRoutes operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddIpRoutes"),
            headers=[
                param[XAmzTargetAddIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_ip_routes_error_mapper,
            request_options=request_options,
        )

    def add_region(
        self, x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddRegionErrorBody]:
        """Adds two domain controllers in the specified Region for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddRegion"),
            headers=[
                param[XAmzTargetAddRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_region_error_mapper,
            request_options=request_options,
        )

    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetAddTagsToResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToResource"),
            headers=[
                param[XAmzTargetAddTagsToResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def cancel_schema_extension(
        self, x_amz_target: XAmzTargetCancelSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelSchemaExtensionErrorBody]:
        """Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started
        replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled
        during any of the following states; Initializing, CreatingSnapshot, and UpdatingSchema.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelSchemaExtension"),
            headers=[
                param[XAmzTargetCancelSchemaExtensionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_schema_extension_error_mapper,
            request_options=request_options,
        )

    def connect_directory(
        self, x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConnectDirectoryErrorBody]:
        """Creates an AD Connector to connect to a self-managed directory. Before you call ConnectDirectory, ensure that
        all of the required permissions have been explicitly granted through a policy. For details about what
        permissions are required to run the ConnectDirectory operation, see Directory Service API Permissions: Actions,
        Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ConnectDirectory"),
            headers=[
                param[XAmzTargetConnectDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=connect_directory_error_mapper,
            request_options=request_options,
        )

    def create_alias(
        self, x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAliasErrorBody]:
        """Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the
        access URL for the directory, such as http://.awsapps.com. After an alias has been created, it cannot be deleted
        or reused, so this operation should only be used when absolutely necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAlias"),
            headers=[
                param[XAmzTargetCreateAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_alias_error_mapper,
            request_options=request_options,
        )

    def create_computer(
        self, x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateComputerErrorBody]:
        """Creates an Active Directory computer object in the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateComputer"),
            headers=[
                param[XAmzTargetCreateComputerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_computer_error_mapper,
            request_options=request_options,
        )

    def create_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetCreateConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateConditionalForwarderErrorBody]:
        """Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders
        are required in order to set up a trust relationship with another domain. The conditional forwarder points to
        the trusted domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateConditionalForwarder"),
            headers=[
                param[XAmzTargetCreateConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    def create_directory(
        self, x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDirectoryErrorBody]:
        """Creates a Simple AD directory. For more information, see Simple Active Directory in the Directory Service
        Admin Guide. Before you call CreateDirectory, ensure that all of the required permissions have been explicitly
        granted through a policy. For details about what permissions are required to run the CreateDirectory operation,
        see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDirectory"),
            headers=[
                param[XAmzTargetCreateDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_directory_error_mapper,
            request_options=request_options,
        )

    def create_log_subscription(
        self, x_amz_target: XAmzTargetCreateLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateLogSubscriptionErrorBody]:
        """Creates a subscription to forward real-time Directory Service domain controller security logs to the
        specified Amazon CloudWatch log group in your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogSubscription"),
            headers=[
                param[XAmzTargetCreateLogSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_log_subscription_error_mapper,
            request_options=request_options,
        )

    def create_microsoft_ad(
        self, x_amz_target: XAmzTargetCreateMicrosoftAdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateMicrosoftAdErrorBody]:
        """Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see Managed
        Microsoft AD in the Directory Service Admin Guide. Before you call CreateMicrosoftAD, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the CreateMicrosoftAD operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateMicrosoftAD"),
            headers=[
                param[XAmzTargetCreateMicrosoftAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_microsoft_ad_error_mapper,
            request_options=request_options,
        )

    def create_snapshot(
        self, x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateSnapshotErrorBody]:
        """Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. You cannot take
        snapshots of AD Connector directories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSnapshot"),
            headers=[
                param[XAmzTargetCreateSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_snapshot_error_mapper,
            request_options=request_options,
        )

    def create_trust(
        self, x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateTrustErrorBody]:
        """Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example,
        you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft
        Active Directory. This would allow you to provide users and groups access to resources in either domain, with a
        single set of credentials. This action initiates the creation of the Amazon Web Services side of a trust
        relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest
        trust or an external trust.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrust"),
            headers=[
                param[XAmzTargetCreateTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_trust_error_mapper,
            request_options=request_options,
        )

    def delete_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConditionalForwarderErrorBody]:
        """Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConditionalForwarder"),
            headers=[
                param[XAmzTargetDeleteConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    def delete_directory(
        self, x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDirectoryErrorBody]:
        """Deletes an Directory Service directory. Before you call DeleteDirectory, ensure that all of the required
        permissions have been explicitly granted through a policy. For details about what permissions are required to
        run the DeleteDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDirectory"),
            headers=[
                param[XAmzTargetDeleteDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_directory_error_mapper,
            request_options=request_options,
        )

    def delete_log_subscription(
        self, x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLogSubscriptionErrorBody]:
        """Deletes the specified log subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogSubscription"),
            headers=[
                param[XAmzTargetDeleteLogSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_log_subscription_error_mapper,
            request_options=request_options,
        )

    def delete_snapshot(
        self, x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSnapshotErrorBody]:
        """Deletes a directory snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSnapshot"),
            headers=[
                param[XAmzTargetDeleteSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_trust(
        self, x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTrustErrorBody]:
        """Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrust"),
            headers=[
                param[XAmzTargetDeleteTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_trust_error_mapper,
            request_options=request_options,
        )

    def deregister_certificate(
        self, x_amz_target: XAmzTargetDeregisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeregisterCertificateErrorBody]:
        """Deletes from the system the certificate that was registered for secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterCertificate"),
            headers=[
                param[XAmzTargetDeregisterCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_certificate_error_mapper,
            request_options=request_options,
        )

    def deregister_event_topic(
        self, x_amz_target: XAmzTargetDeregisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeregisterEventTopicErrorBody]:
        """Removes the specified directory as a publisher to the specified Amazon SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterEventTopic"),
            headers=[
                param[XAmzTargetDeregisterEventTopicOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_event_topic_error_mapper,
            request_options=request_options,
        )

    def describe_certificate(
        self, x_amz_target: XAmzTargetDescribeCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeCertificateErrorBody]:
        """Displays information about the certificate registered for secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCertificate"),
            headers=[
                param[XAmzTargetDescribeCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    def describe_client_authentication_settings(
        self,
        x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeClientAuthenticationSettingsErrorBody]:
        """Retrieves information about the type of client authentication for the specified directory, if the type is
        specified. If no type is specified, information about all client authentication types that are supported for the
        specified directory is retrieved. Currently, only SmartCard is supported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClientAuthenticationSettings"),
            headers=[
                param[XAmzTargetDescribeClientAuthenticationSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_client_authentication_settings_error_mapper,
            request_options=request_options,
        )

    def describe_conditional_forwarders(
        self,
        x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConditionalForwardersErrorBody]:
        """Obtains information about the conditional forwarders for this account. If no input parameters are provided
        for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConditionalForwarders"),
            headers=[
                param[XAmzTargetDescribeConditionalForwardersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_conditional_forwarders_error_mapper,
            request_options=request_options,
        )

    def describe_directories(
        self, x_amz_target: XAmzTargetDescribeDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDirectoriesErrorBody]:
        """Obtains information about the directories that belong to this account. You can retrieve information about
        specific directories by passing the directory identifiers in the DirectoryIds parameter. Otherwise, all
        directories that belong to the current account are returned. This operation supports pagination with the use of
        the NextToken request and response parameters. If more results are available, the
        DescribeDirectoriesResult.NextToken member contains a token that you pass in the next call to
        DescribeDirectories to retrieve the next set of items. You can also specify a maximum number of return results
        with the Limit parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDirectories"),
            headers=[
                param[XAmzTargetDescribeDirectoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_directories_error_mapper,
            request_options=request_options,
        )

    def describe_domain_controllers(
        self,
        x_amz_target: XAmzTargetDescribeDomainControllersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainControllersErrorBody]:
        """Provides information about any domain controllers in your directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDomainControllers"),
            headers=[
                param[XAmzTargetDescribeDomainControllersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_domain_controllers_error_mapper,
            request_options=request_options,
        )

    def describe_event_topics(
        self, x_amz_target: XAmzTargetDescribeEventTopicsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventTopicsErrorBody]:
        """Obtains information about which Amazon SNS topics receive status messages from the specified directory. If no
        input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations
        in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventTopics"),
            headers=[
                param[XAmzTargetDescribeEventTopicsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_topics_error_mapper,
            request_options=request_options,
        )

    def describe_ldaps_settings(
        self, x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLdapsSettingsErrorBody]:
        """Describes the status of LDAP security for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLDAPSSettings"),
            headers=[
                param[XAmzTargetDescribeLdapsSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_ldaps_settings_error_mapper,
            request_options=request_options,
        )

    def describe_regions(
        self, x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegionsErrorBody]:
        """Provides information about the Regions that are configured for multi-Region replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegions"),
            headers=[
                param[XAmzTargetDescribeRegionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_regions_error_mapper,
            request_options=request_options,
        )

    def describe_settings(
        self, x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSettingsErrorBody]:
        """Retrieves information about the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSettings"),
            headers=[
                param[XAmzTargetDescribeSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_settings_error_mapper,
            request_options=request_options,
        )

    def describe_shared_directories(
        self,
        x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSharedDirectoriesErrorBody]:
        """Returns the shared directories in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSharedDirectories"),
            headers=[
                param[XAmzTargetDescribeSharedDirectoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_shared_directories_error_mapper,
            request_options=request_options,
        )

    def describe_snapshots(
        self, x_amz_target: XAmzTargetDescribeSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSnapshotsErrorBody]:
        """Obtains information about the directory snapshots that belong to this account. This operation supports
        pagination with the use of the NextToken request and response parameters. If more results are available, the
        DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to
        retrieve the next set of items. You can also specify a maximum number of return results with the Limit
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSnapshots"),
            headers=[
                param[XAmzTargetDescribeSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_snapshots_error_mapper,
            request_options=request_options,
        )

    def describe_trusts(
        self, x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTrustsErrorBody]:
        """Obtains information about the trust relationships for this account. If no input parameters are provided, such
        as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrusts"),
            headers=[
                param[XAmzTargetDescribeTrustsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trusts_error_mapper,
            request_options=request_options,
        )

    def describe_update_directory(
        self,
        x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUpdateDirectoryErrorBody]:
        """Describes the updates of a directory for a particular update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeUpdateDirectory"),
            headers=[
                param[XAmzTargetDescribeUpdateDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_update_directory_error_mapper,
            request_options=request_options,
        )

    def disable_client_authentication(
        self,
        x_amz_target: XAmzTargetDisableClientAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableClientAuthenticationErrorBody]:
        """Disables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableClientAuthentication"),
            headers=[
                param[XAmzTargetDisableClientAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_client_authentication_error_mapper,
            request_options=request_options,
        )

    def disable_ldaps(
        self, x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableLdapsErrorBody]:
        """Deactivates LDAP secure calls for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableLDAPS"),
            headers=[
                param[XAmzTargetDisableLdapsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_ldaps_error_mapper,
            request_options=request_options,
        )

    def disable_radius(
        self, x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableRadiusErrorBody]:
        """Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS)
        server for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableRadius"),
            headers=[
                param[XAmzTargetDisableRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_radius_error_mapper,
            request_options=request_options,
        )

    def disable_sso(
        self, x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableSsoErrorBody]:
        """Disables single-sign on for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableSso"),
            headers=[
                param[XAmzTargetDisableSsoOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_sso_error_mapper,
            request_options=request_options,
        )

    def enable_client_authentication(
        self,
        x_amz_target: XAmzTargetEnableClientAuthenticationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableClientAuthenticationErrorBody]:
        """Enables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableClientAuthentication"),
            headers=[
                param[XAmzTargetEnableClientAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_client_authentication_error_mapper,
            request_options=request_options,
        )

    def enable_ldaps(
        self, x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableLdapsErrorBody]:
        """Activates the switch for the specific directory to always use LDAP secure calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableLDAPS"),
            headers=[
                param[XAmzTargetEnableLdapsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_ldaps_error_mapper,
            request_options=request_options,
        )

    def enable_radius(
        self, x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableRadiusErrorBody]:
        """Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server
        for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableRadius"),
            headers=[
                param[XAmzTargetEnableRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_radius_error_mapper,
            request_options=request_options,
        )

    def enable_sso(
        self, x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableSsoErrorBody]:
        """Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain
        Amazon Web Services services from a computer joined to the directory without having to enter their credentials
        separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableSso"),
            headers=[
                param[XAmzTargetEnableSsoOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_sso_error_mapper,
            request_options=request_options,
        )

    def get_directory_limits(
        self, x_amz_target: XAmzTargetGetDirectoryLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDirectoryLimitsErrorBody]:
        """Obtains directory limit information for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDirectoryLimits"),
            headers=[
                param[XAmzTargetGetDirectoryLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_directory_limits_error_mapper,
            request_options=request_options,
        )

    def get_snapshot_limits(
        self, x_amz_target: XAmzTargetGetSnapshotLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSnapshotLimitsErrorBody]:
        """Obtains the manual snapshot limits for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSnapshotLimits"),
            headers=[
                param[XAmzTargetGetSnapshotLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_snapshot_limits_error_mapper,
            request_options=request_options,
        )

    def list_certificates(
        self, x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCertificatesErrorBody]:
        """For the specified directory, lists all the certificates registered for a secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCertificates"),
            headers=[
                param[XAmzTargetListCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    def list_ip_routes(
        self, x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIpRoutesErrorBody]:
        """Lists the address blocks that you have added to a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIpRoutes"),
            headers=[
                param[XAmzTargetListIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_ip_routes_error_mapper,
            request_options=request_options,
        )

    def list_log_subscriptions(
        self, x_amz_target: XAmzTargetListLogSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLogSubscriptionsErrorBody]:
        """Lists the active log subscriptions for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogSubscriptions"),
            headers=[
                param[XAmzTargetListLogSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_log_subscriptions_error_mapper,
            request_options=request_options,
        )

    def list_schema_extensions(
        self, x_amz_target: XAmzTargetListSchemaExtensionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSchemaExtensionsErrorBody]:
        """Lists all schema extensions applied to a Microsoft AD Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSchemaExtensions"),
            headers=[
                param[XAmzTargetListSchemaExtensionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_schema_extensions_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def register_certificate(
        self, x_amz_target: XAmzTargetRegisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterCertificateErrorBody]:
        """Registers a certificate for a secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterCertificate"),
            headers=[
                param[XAmzTargetRegisterCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    def register_event_topic(
        self, x_amz_target: XAmzTargetRegisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterEventTopicErrorBody]:
        """Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the
        specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory
        changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You
        also receive a notification when the directory returns to an Active status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterEventTopic"),
            headers=[
                param[XAmzTargetRegisterEventTopicOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_event_topic_error_mapper,
            request_options=request_options,
        )

    def reject_shared_directory(
        self, x_amz_target: XAmzTargetRejectSharedDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RejectSharedDirectoryErrorBody]:
        """Rejects a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectSharedDirectory"),
            headers=[
                param[XAmzTargetRejectSharedDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reject_shared_directory_error_mapper,
            request_options=request_options,
        )

    def remove_ip_routes(
        self, x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveIpRoutesErrorBody]:
        """Removes IP address blocks from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveIpRoutes"),
            headers=[
                param[XAmzTargetRemoveIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_ip_routes_error_mapper,
            request_options=request_options,
        )

    def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveRegionErrorBody]:
        """Stops all replication and removes the domain controllers from the specified Region. You cannot remove the
        primary Region with this operation. Instead, use the DeleteDirectory API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveRegion"),
            headers=[
                param[XAmzTargetRemoveRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_region_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes tags from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    def reset_user_password(
        self, x_amz_target: XAmzTargetResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ResetUserPasswordErrorBody]:
        """Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will
        become enabled and can be authenticated following the API call. You can reset the password for any user in your
        directory with the following exceptions: For Simple AD, you cannot reset the password for any user that is a
        member of either the Domain Admins or Enterprise Admins group except for the administrator user. For Managed
        Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you
        typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web
        Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see
        What Gets Created in the Directory Service Administration Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResetUserPassword"),
            headers=[
                param[XAmzTargetResetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reset_user_password_error_mapper,
            request_options=request_options,
        )

    def restore_from_snapshot(
        self, x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreFromSnapshotErrorBody]:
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
            error_mapper=restore_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def share_directory(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ShareDirectoryErrorBody]:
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
            error_mapper=share_directory_error_mapper,
            request_options=request_options,
        )

    def start_schema_extension(
        self, x_amz_target: XAmzTargetStartSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartSchemaExtensionErrorBody]:
        """Applies a schema extension to a Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSchemaExtension"),
            headers=[
                param[XAmzTargetStartSchemaExtensionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_schema_extension_error_mapper,
            request_options=request_options,
        )

    def unshare_directory(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnshareDirectoryErrorBody]:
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
            error_mapper=unshare_directory_error_mapper,
            request_options=request_options,
        )

    def update_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateConditionalForwarderErrorBody]:
        """Updates a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateConditionalForwarder"),
            headers=[
                param[XAmzTargetUpdateConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    def update_directory_setup(
        self, x_amz_target: XAmzTargetUpdateDirectorySetupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDirectorySetupErrorBody]:
        """Updates directory configuration for the specified update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDirectorySetup"),
            headers=[
                param[XAmzTargetUpdateDirectorySetupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_directory_setup_error_mapper,
            request_options=request_options,
        )

    def update_number_of_domain_controllers(
        self,
        x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNumberOfDomainControllersErrorBody]:
        """Adds or removes domain controllers to or from the directory. Based on the difference between current value
        and new value (provided through this API call), domain controllers will be added or removed. It may take up to
        45 minutes for any new domain controllers to become fully active once the requested number of domain controllers
        is updated. During this time, you cannot make another update request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNumberOfDomainControllers"),
            headers=[
                param[XAmzTargetUpdateNumberOfDomainControllersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_number_of_domain_controllers_error_mapper,
            request_options=request_options,
        )

    def update_radius(
        self, x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRadiusErrorBody]:
        """Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or
        Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRadius"),
            headers=[
                param[XAmzTargetUpdateRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_radius_error_mapper,
            request_options=request_options,
        )

    def update_settings(
        self, x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSettingsErrorBody]:
        """Updates the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSettings"),
            headers=[
                param[XAmzTargetUpdateSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_settings_error_mapper,
            request_options=request_options,
        )

    def update_trust(
        self, x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTrustErrorBody]:
        """Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active
        Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrust"),
            headers=[
                param[XAmzTargetUpdateTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_trust_error_mapper,
            request_options=request_options,
        )

    def verify_trust(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyTrustErrorBody]:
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
            error_mapper=verify_trust_error_mapper,
            request_options=request_options,
        )


class AsyncAwsDirectoryServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_shared_directory(
        self,
        x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptSharedDirectoryErrorBody]:
        """Accepts a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptSharedDirectory"),
            headers=[
                param[XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=accept_shared_directory_error_mapper,
            request_options=request_options,
        )

    async def add_ip_routes(
        self, x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddIpRoutesErrorBody]:
        """If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR
        address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds
        this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from
        your Microsoft AD on Amazon Web Services to a peer VPC. Before you call AddIpRoutes, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the AddIpRoutes operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddIpRoutes"),
            headers=[
                param[XAmzTargetAddIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_ip_routes_error_mapper,
            request_options=request_options,
        )

    async def add_region(
        self, x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddRegionErrorBody]:
        """Adds two domain controllers in the specified Region for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddRegion"),
            headers=[
                param[XAmzTargetAddRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_region_error_mapper,
            request_options=request_options,
        )

    async def add_tags_to_resource(
        self,
        x_amz_target: XAmzTargetAddTagsToResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToResource"),
            headers=[
                param[XAmzTargetAddTagsToResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def cancel_schema_extension(
        self,
        x_amz_target: XAmzTargetCancelSchemaExtensionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelSchemaExtensionErrorBody]:
        """Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started
        replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled
        during any of the following states; Initializing, CreatingSnapshot, and UpdatingSchema.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelSchemaExtension"),
            headers=[
                param[XAmzTargetCancelSchemaExtensionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_schema_extension_error_mapper,
            request_options=request_options,
        )

    async def connect_directory(
        self, x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConnectDirectoryErrorBody]:
        """Creates an AD Connector to connect to a self-managed directory. Before you call ConnectDirectory, ensure that
        all of the required permissions have been explicitly granted through a policy. For details about what
        permissions are required to run the ConnectDirectory operation, see Directory Service API Permissions: Actions,
        Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ConnectDirectory"),
            headers=[
                param[XAmzTargetConnectDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=connect_directory_error_mapper,
            request_options=request_options,
        )

    async def create_alias(
        self, x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAliasErrorBody]:
        """Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the
        access URL for the directory, such as http://.awsapps.com. After an alias has been created, it cannot be deleted
        or reused, so this operation should only be used when absolutely necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAlias"),
            headers=[
                param[XAmzTargetCreateAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_alias_error_mapper,
            request_options=request_options,
        )

    async def create_computer(
        self, x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateComputerErrorBody]:
        """Creates an Active Directory computer object in the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateComputer"),
            headers=[
                param[XAmzTargetCreateComputerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_computer_error_mapper,
            request_options=request_options,
        )

    async def create_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetCreateConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateConditionalForwarderErrorBody]:
        """Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders
        are required in order to set up a trust relationship with another domain. The conditional forwarder points to
        the trusted domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateConditionalForwarder"),
            headers=[
                param[XAmzTargetCreateConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    async def create_directory(
        self, x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDirectoryErrorBody]:
        """Creates a Simple AD directory. For more information, see Simple Active Directory in the Directory Service
        Admin Guide. Before you call CreateDirectory, ensure that all of the required permissions have been explicitly
        granted through a policy. For details about what permissions are required to run the CreateDirectory operation,
        see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDirectory"),
            headers=[
                param[XAmzTargetCreateDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_directory_error_mapper,
            request_options=request_options,
        )

    async def create_log_subscription(
        self,
        x_amz_target: XAmzTargetCreateLogSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLogSubscriptionErrorBody]:
        """Creates a subscription to forward real-time Directory Service domain controller security logs to the
        specified Amazon CloudWatch log group in your Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLogSubscription"),
            headers=[
                param[XAmzTargetCreateLogSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_log_subscription_error_mapper,
            request_options=request_options,
        )

    async def create_microsoft_ad(
        self,
        x_amz_target: XAmzTargetCreateMicrosoftAdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateMicrosoftAdErrorBody]:
        """Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see Managed
        Microsoft AD in the Directory Service Admin Guide. Before you call CreateMicrosoftAD, ensure that all of the
        required permissions have been explicitly granted through a policy. For details about what permissions are
        required to run the CreateMicrosoftAD operation, see Directory Service API Permissions: Actions, Resources, and
        Conditions Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateMicrosoftAD"),
            headers=[
                param[XAmzTargetCreateMicrosoftAdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_microsoft_ad_error_mapper,
            request_options=request_options,
        )

    async def create_snapshot(
        self, x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateSnapshotErrorBody]:
        """Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. You cannot take
        snapshots of AD Connector directories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSnapshot"),
            headers=[
                param[XAmzTargetCreateSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_snapshot_error_mapper,
            request_options=request_options,
        )

    async def create_trust(
        self, x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateTrustErrorBody]:
        """Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example,
        you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft
        Active Directory. This would allow you to provide users and groups access to resources in either domain, with a
        single set of credentials. This action initiates the creation of the Amazon Web Services side of a trust
        relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest
        trust or an external trust.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrust"),
            headers=[
                param[XAmzTargetCreateTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_trust_error_mapper,
            request_options=request_options,
        )

    async def delete_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConditionalForwarderErrorBody]:
        """Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConditionalForwarder"),
            headers=[
                param[XAmzTargetDeleteConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    async def delete_directory(
        self, x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDirectoryErrorBody]:
        """Deletes an Directory Service directory. Before you call DeleteDirectory, ensure that all of the required
        permissions have been explicitly granted through a policy. For details about what permissions are required to
        run the DeleteDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions
        Reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDirectory"),
            headers=[
                param[XAmzTargetDeleteDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_directory_error_mapper,
            request_options=request_options,
        )

    async def delete_log_subscription(
        self,
        x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLogSubscriptionErrorBody]:
        """Deletes the specified log subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLogSubscription"),
            headers=[
                param[XAmzTargetDeleteLogSubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_log_subscription_error_mapper,
            request_options=request_options,
        )

    async def delete_snapshot(
        self, x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSnapshotErrorBody]:
        """Deletes a directory snapshot.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSnapshot"),
            headers=[
                param[XAmzTargetDeleteSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_trust(
        self, x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTrustErrorBody]:
        """Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrust"),
            headers=[
                param[XAmzTargetDeleteTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_trust_error_mapper,
            request_options=request_options,
        )

    async def deregister_certificate(
        self,
        x_amz_target: XAmzTargetDeregisterCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterCertificateErrorBody]:
        """Deletes from the system the certificate that was registered for secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterCertificate"),
            headers=[
                param[XAmzTargetDeregisterCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_certificate_error_mapper,
            request_options=request_options,
        )

    async def deregister_event_topic(
        self,
        x_amz_target: XAmzTargetDeregisterEventTopicOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterEventTopicErrorBody]:
        """Removes the specified directory as a publisher to the specified Amazon SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterEventTopic"),
            headers=[
                param[XAmzTargetDeregisterEventTopicOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_event_topic_error_mapper,
            request_options=request_options,
        )

    async def describe_certificate(
        self,
        x_amz_target: XAmzTargetDescribeCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCertificateErrorBody]:
        """Displays information about the certificate registered for secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCertificate"),
            headers=[
                param[XAmzTargetDescribeCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    async def describe_client_authentication_settings(
        self,
        x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeClientAuthenticationSettingsErrorBody]:
        """Retrieves information about the type of client authentication for the specified directory, if the type is
        specified. If no type is specified, information about all client authentication types that are supported for the
        specified directory is retrieved. Currently, only SmartCard is supported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClientAuthenticationSettings"),
            headers=[
                param[XAmzTargetDescribeClientAuthenticationSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_client_authentication_settings_error_mapper,
            request_options=request_options,
        )

    async def describe_conditional_forwarders(
        self,
        x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConditionalForwardersErrorBody]:
        """Obtains information about the conditional forwarders for this account. If no input parameters are provided
        for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConditionalForwarders"),
            headers=[
                param[XAmzTargetDescribeConditionalForwardersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_conditional_forwarders_error_mapper,
            request_options=request_options,
        )

    async def describe_directories(
        self,
        x_amz_target: XAmzTargetDescribeDirectoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDirectoriesErrorBody]:
        """Obtains information about the directories that belong to this account. You can retrieve information about
        specific directories by passing the directory identifiers in the DirectoryIds parameter. Otherwise, all
        directories that belong to the current account are returned. This operation supports pagination with the use of
        the NextToken request and response parameters. If more results are available, the
        DescribeDirectoriesResult.NextToken member contains a token that you pass in the next call to
        DescribeDirectories to retrieve the next set of items. You can also specify a maximum number of return results
        with the Limit parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDirectories"),
            headers=[
                param[XAmzTargetDescribeDirectoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_directories_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_controllers(
        self,
        x_amz_target: XAmzTargetDescribeDomainControllersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainControllersErrorBody]:
        """Provides information about any domain controllers in your directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDomainControllers"),
            headers=[
                param[XAmzTargetDescribeDomainControllersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_domain_controllers_error_mapper,
            request_options=request_options,
        )

    async def describe_event_topics(
        self,
        x_amz_target: XAmzTargetDescribeEventTopicsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventTopicsErrorBody]:
        """Obtains information about which Amazon SNS topics receive status messages from the specified directory. If no
        input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations
        in the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventTopics"),
            headers=[
                param[XAmzTargetDescribeEventTopicsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_topics_error_mapper,
            request_options=request_options,
        )

    async def describe_ldaps_settings(
        self,
        x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLdapsSettingsErrorBody]:
        """Describes the status of LDAP security for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLDAPSSettings"),
            headers=[
                param[XAmzTargetDescribeLdapsSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_ldaps_settings_error_mapper,
            request_options=request_options,
        )

    async def describe_regions(
        self, x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegionsErrorBody]:
        """Provides information about the Regions that are configured for multi-Region replication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegions"),
            headers=[
                param[XAmzTargetDescribeRegionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_regions_error_mapper,
            request_options=request_options,
        )

    async def describe_settings(
        self, x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSettingsErrorBody]:
        """Retrieves information about the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSettings"),
            headers=[
                param[XAmzTargetDescribeSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_settings_error_mapper,
            request_options=request_options,
        )

    async def describe_shared_directories(
        self,
        x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSharedDirectoriesErrorBody]:
        """Returns the shared directories in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSharedDirectories"),
            headers=[
                param[XAmzTargetDescribeSharedDirectoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_shared_directories_error_mapper,
            request_options=request_options,
        )

    async def describe_snapshots(
        self,
        x_amz_target: XAmzTargetDescribeSnapshotsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSnapshotsErrorBody]:
        """Obtains information about the directory snapshots that belong to this account. This operation supports
        pagination with the use of the NextToken request and response parameters. If more results are available, the
        DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to
        retrieve the next set of items. You can also specify a maximum number of return results with the Limit
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeSnapshots"),
            headers=[
                param[XAmzTargetDescribeSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_snapshots_error_mapper,
            request_options=request_options,
        )

    async def describe_trusts(
        self, x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTrustsErrorBody]:
        """Obtains information about the trust relationships for this account. If no input parameters are provided, such
        as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrusts"),
            headers=[
                param[XAmzTargetDescribeTrustsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trusts_error_mapper,
            request_options=request_options,
        )

    async def describe_update_directory(
        self,
        x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUpdateDirectoryErrorBody]:
        """Describes the updates of a directory for a particular update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeUpdateDirectory"),
            headers=[
                param[XAmzTargetDescribeUpdateDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_update_directory_error_mapper,
            request_options=request_options,
        )

    async def disable_client_authentication(
        self,
        x_amz_target: XAmzTargetDisableClientAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableClientAuthenticationErrorBody]:
        """Disables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableClientAuthentication"),
            headers=[
                param[XAmzTargetDisableClientAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_client_authentication_error_mapper,
            request_options=request_options,
        )

    async def disable_ldaps(
        self, x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableLdapsErrorBody]:
        """Deactivates LDAP secure calls for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableLDAPS"),
            headers=[
                param[XAmzTargetDisableLdapsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_ldaps_error_mapper,
            request_options=request_options,
        )

    async def disable_radius(
        self, x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableRadiusErrorBody]:
        """Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS)
        server for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableRadius"),
            headers=[
                param[XAmzTargetDisableRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_radius_error_mapper,
            request_options=request_options,
        )

    async def disable_sso(
        self, x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableSsoErrorBody]:
        """Disables single-sign on for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableSso"),
            headers=[
                param[XAmzTargetDisableSsoOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_sso_error_mapper,
            request_options=request_options,
        )

    async def enable_client_authentication(
        self,
        x_amz_target: XAmzTargetEnableClientAuthenticationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableClientAuthenticationErrorBody]:
        """Enables alternative client authentication methods for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableClientAuthentication"),
            headers=[
                param[XAmzTargetEnableClientAuthenticationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_client_authentication_error_mapper,
            request_options=request_options,
        )

    async def enable_ldaps(
        self, x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableLdapsErrorBody]:
        """Activates the switch for the specific directory to always use LDAP secure calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableLDAPS"),
            headers=[
                param[XAmzTargetEnableLdapsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_ldaps_error_mapper,
            request_options=request_options,
        )

    async def enable_radius(
        self, x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableRadiusErrorBody]:
        """Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server
        for an AD Connector or Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableRadius"),
            headers=[
                param[XAmzTargetEnableRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_radius_error_mapper,
            request_options=request_options,
        )

    async def enable_sso(
        self, x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableSsoErrorBody]:
        """Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain
        Amazon Web Services services from a computer joined to the directory without having to enter their credentials
        separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableSso"),
            headers=[
                param[XAmzTargetEnableSsoOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_sso_error_mapper,
            request_options=request_options,
        )

    async def get_directory_limits(
        self,
        x_amz_target: XAmzTargetGetDirectoryLimitsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDirectoryLimitsErrorBody]:
        """Obtains directory limit information for the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDirectoryLimits"),
            headers=[
                param[XAmzTargetGetDirectoryLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_directory_limits_error_mapper,
            request_options=request_options,
        )

    async def get_snapshot_limits(
        self,
        x_amz_target: XAmzTargetGetSnapshotLimitsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSnapshotLimitsErrorBody]:
        """Obtains the manual snapshot limits for a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSnapshotLimits"),
            headers=[
                param[XAmzTargetGetSnapshotLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_snapshot_limits_error_mapper,
            request_options=request_options,
        )

    async def list_certificates(
        self, x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCertificatesErrorBody]:
        """For the specified directory, lists all the certificates registered for a secure LDAP or client certificate
        authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCertificates"),
            headers=[
                param[XAmzTargetListCertificatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    async def list_ip_routes(
        self, x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIpRoutesErrorBody]:
        """Lists the address blocks that you have added to a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIpRoutes"),
            headers=[
                param[XAmzTargetListIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_ip_routes_error_mapper,
            request_options=request_options,
        )

    async def list_log_subscriptions(
        self,
        x_amz_target: XAmzTargetListLogSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListLogSubscriptionsErrorBody]:
        """Lists the active log subscriptions for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLogSubscriptions"),
            headers=[
                param[XAmzTargetListLogSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_log_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def list_schema_extensions(
        self,
        x_amz_target: XAmzTargetListSchemaExtensionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSchemaExtensionsErrorBody]:
        """Lists all schema extensions applied to a Microsoft AD Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSchemaExtensions"),
            headers=[
                param[XAmzTargetListSchemaExtensionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_schema_extensions_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def register_certificate(
        self,
        x_amz_target: XAmzTargetRegisterCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterCertificateErrorBody]:
        """Registers a certificate for a secure LDAP or client certificate authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterCertificate"),
            headers=[
                param[XAmzTargetRegisterCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    async def register_event_topic(
        self,
        x_amz_target: XAmzTargetRegisterEventTopicOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterEventTopicErrorBody]:
        """Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the
        specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory
        changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You
        also receive a notification when the directory returns to an Active status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterEventTopic"),
            headers=[
                param[XAmzTargetRegisterEventTopicOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_event_topic_error_mapper,
            request_options=request_options,
        )

    async def reject_shared_directory(
        self,
        x_amz_target: XAmzTargetRejectSharedDirectoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectSharedDirectoryErrorBody]:
        """Rejects a directory sharing request that was sent from the directory owner account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RejectSharedDirectory"),
            headers=[
                param[XAmzTargetRejectSharedDirectoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reject_shared_directory_error_mapper,
            request_options=request_options,
        )

    async def remove_ip_routes(
        self, x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveIpRoutesErrorBody]:
        """Removes IP address blocks from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveIpRoutes"),
            headers=[
                param[XAmzTargetRemoveIpRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_ip_routes_error_mapper,
            request_options=request_options,
        )

    async def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveRegionErrorBody]:
        """Stops all replication and removes the domain controllers from the specified Region. You cannot remove the
        primary Region with this operation. Instead, use the DeleteDirectory API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveRegion"),
            headers=[
                param[XAmzTargetRemoveRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_region_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes tags from a directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    async def reset_user_password(
        self,
        x_amz_target: XAmzTargetResetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetUserPasswordErrorBody]:
        """Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will
        become enabled and can be authenticated following the API call. You can reset the password for any user in your
        directory with the following exceptions: For Simple AD, you cannot reset the password for any user that is a
        member of either the Domain Admins or Enterprise Admins group except for the administrator user. For Managed
        Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you
        typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web
        Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see
        What Gets Created in the Directory Service Administration Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResetUserPassword"),
            headers=[
                param[XAmzTargetResetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reset_user_password_error_mapper,
            request_options=request_options,
        )

    async def restore_from_snapshot(
        self,
        x_amz_target: XAmzTargetRestoreFromSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreFromSnapshotErrorBody]:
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
            error_mapper=restore_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def share_directory(
        self, x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ShareDirectoryErrorBody]:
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
            error_mapper=share_directory_error_mapper,
            request_options=request_options,
        )

    async def start_schema_extension(
        self,
        x_amz_target: XAmzTargetStartSchemaExtensionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartSchemaExtensionErrorBody]:
        """Applies a schema extension to a Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSchemaExtension"),
            headers=[
                param[XAmzTargetStartSchemaExtensionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_schema_extension_error_mapper,
            request_options=request_options,
        )

    async def unshare_directory(
        self, x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnshareDirectoryErrorBody]:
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
            error_mapper=unshare_directory_error_mapper,
            request_options=request_options,
        )

    async def update_conditional_forwarder(
        self,
        x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateConditionalForwarderErrorBody]:
        """Updates a conditional forwarder that has been set up for your Amazon Web Services directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateConditionalForwarder"),
            headers=[
                param[XAmzTargetUpdateConditionalForwarderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_conditional_forwarder_error_mapper,
            request_options=request_options,
        )

    async def update_directory_setup(
        self,
        x_amz_target: XAmzTargetUpdateDirectorySetupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDirectorySetupErrorBody]:
        """Updates directory configuration for the specified update type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDirectorySetup"),
            headers=[
                param[XAmzTargetUpdateDirectorySetupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_directory_setup_error_mapper,
            request_options=request_options,
        )

    async def update_number_of_domain_controllers(
        self,
        x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNumberOfDomainControllersErrorBody]:
        """Adds or removes domain controllers to or from the directory. Based on the difference between current value
        and new value (provided through this API call), domain controllers will be added or removed. It may take up to
        45 minutes for any new domain controllers to become fully active once the requested number of domain controllers
        is updated. During this time, you cannot make another update request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateNumberOfDomainControllers"),
            headers=[
                param[XAmzTargetUpdateNumberOfDomainControllersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_number_of_domain_controllers_error_mapper,
            request_options=request_options,
        )

    async def update_radius(
        self, x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRadiusErrorBody]:
        """Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or
        Microsoft AD directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRadius"),
            headers=[
                param[XAmzTargetUpdateRadiusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_radius_error_mapper,
            request_options=request_options,
        )

    async def update_settings(
        self, x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSettingsErrorBody]:
        """Updates the configurable settings for the specified directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSettings"),
            headers=[
                param[XAmzTargetUpdateSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_settings_error_mapper,
            request_options=request_options,
        )

    async def update_trust(
        self, x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTrustErrorBody]:
        """Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active
        Directory.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrust"),
            headers=[
                param[XAmzTargetUpdateTrustOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_trust_error_mapper,
            request_options=request_options,
        )

    async def verify_trust(
        self, x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyTrustErrorBody]:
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
            error_mapper=verify_trust_error_mapper,
            request_options=request_options,
        )
