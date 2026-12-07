from .authentication_protocol import AuthenticationProtocol, AuthenticationProtocolOrStr
from .ca_enrollment_policy_status import CaEnrollmentPolicyStatus, CaEnrollmentPolicyStatusOrStr
from .data_access_status import DataAccessStatus, DataAccessStatusOrStr
from .directory_size import DirectorySize, DirectorySizeOrStr
from .edition import Edition, EditionOrStr
from .edition_directory_description import EditionDirectoryDescription, EditionDirectoryDescriptionOrStr
from .group_scope import GroupScope, GroupScopeOrStr
from .group_scope_group import GroupScopeGroup, GroupScopeGroupOrStr
from .group_scope_groups_create_group_request import (
    GroupScopeGroupsCreateGroupRequest,
    GroupScopeGroupsCreateGroupRequestOrStr,
)
from .group_type import GroupType, GroupTypeOrStr
from .ip_route_status_msg import IpRouteStatusMsg, IpRouteStatusMsgOrStr
from .ldaps_status import LdapsStatus, LdapsStatusOrStr
from .member_type import MemberType, MemberTypeOrStr
from .network_type import NetworkType, NetworkTypeOrStr
from .network_type_create_directory_request import (
    NetworkTypeCreateDirectoryRequest,
    NetworkTypeCreateDirectoryRequestOrStr,
)
from .network_type_create_microsoft_ad_request import (
    NetworkTypeCreateMicrosoftAdRequest,
    NetworkTypeCreateMicrosoftAdRequestOrStr,
)
from .network_type_directory_description import NetworkTypeDirectoryDescription, NetworkTypeDirectoryDescriptionOrStr
from .network_type_network_update_settings import (
    NetworkTypeNetworkUpdateSettings,
    NetworkTypeNetworkUpdateSettingsOrStr,
)
from .network_type_owner_directory_description import (
    NetworkTypeOwnerDirectoryDescription,
    NetworkTypeOwnerDirectoryDescriptionOrStr,
)
from .os_version import OsVersion, OsVersionOrStr
from .os_version_os_update_settings import OsVersionOsUpdateSettings, OsVersionOsUpdateSettingsOrStr
from .radius_status import RadiusStatus, RadiusStatusOrStr
from .radius_status_owner_directory_description import (
    RadiusStatusOwnerDirectoryDescription,
    RadiusStatusOwnerDirectoryDescriptionOrStr,
)
from .reason import Reason, ReasonOrStr
from .reason_iamauth import ReasonIamauth, ReasonIamauthOrStr
from .region_type import RegionType, RegionTypeOrStr
from .replication_scope import ReplicationScope, ReplicationScopeOrStr
from .request_detailed_status import RequestDetailedStatus, RequestDetailedStatusOrStr
from .request_status import RequestStatus, RequestStatusOrStr
from .schema_extension_status import SchemaExtensionStatus, SchemaExtensionStatusOrStr
from .selective_auth import SelectiveAuth, SelectiveAuthOrStr
from .selective_auth_trust import SelectiveAuthTrust, SelectiveAuthTrustOrStr
from .selective_auth_update_trust_request import SelectiveAuthUpdateTrustRequest, SelectiveAuthUpdateTrustRequestOrStr
from .share_method import ShareMethod, ShareMethodOrStr
from .share_method_share_directory_request import (
    ShareMethodShareDirectoryRequest,
    ShareMethodShareDirectoryRequestOrStr,
)
from .share_status import ShareStatus, ShareStatusOrStr
from .size import Size, SizeOrStr
from .size_directory_description import SizeDirectoryDescription, SizeDirectoryDescriptionOrStr
from .stage import Stage, StageOrStr
from .state import State, StateOrStr
from .status import Status, StatusOrStr
from .status_aws_directory_service_operations_api import (
    StatusAwsDirectoryServiceOperationsApi,
    StatusAwsDirectoryServiceOperationsApiOrStr,
)
from .status_describe_settings_request import StatusDescribeSettingsRequest, StatusDescribeSettingsRequestOrStr
from .status_domain_controller import StatusDomainController, StatusDomainControllerOrStr
from .status_event_topic import StatusEventTopic, StatusEventTopicOrStr
from .status_region_description import StatusRegionDescription, StatusRegionDescriptionOrStr
from .status_snapshot import StatusSnapshot, StatusSnapshotOrStr
from .status_update_info_entry import StatusUpdateInfoEntry, StatusUpdateInfoEntryOrStr
from .trust_direction import TrustDirection, TrustDirectionOrStr
from .trust_direction_trust import TrustDirectionTrust, TrustDirectionTrustOrStr
from .trust_state import TrustState, TrustStateOrStr
from .trust_type import TrustType, TrustTypeOrStr
from .type import Type, TypeOrStr
from .type_client_authentication_setting_info import (
    TypeClientAuthenticationSettingInfo,
    TypeClientAuthenticationSettingInfoOrStr,
)
from .type_describe_client_authentication_settings_request import (
    TypeDescribeClientAuthenticationSettingsRequest,
    TypeDescribeClientAuthenticationSettingsRequestOrStr,
)
from .type_describe_ldaps_settings_request import (
    TypeDescribeLdapsSettingsRequest,
    TypeDescribeLdapsSettingsRequestOrStr,
)
from .type_directory_description import TypeDirectoryDescription, TypeDirectoryDescriptionOrStr
from .type_disable_client_authentication_request import (
    TypeDisableClientAuthenticationRequest,
    TypeDisableClientAuthenticationRequestOrStr,
)
from .type_enable_client_authentication_request import (
    TypeEnableClientAuthenticationRequest,
    TypeEnableClientAuthenticationRequestOrStr,
)
from .type_snapshot import TypeSnapshot, TypeSnapshotOrStr
from .update_type import UpdateType, UpdateTypeOrStr
from .update_type_aws_directory_service_groups_api import (
    UpdateTypeAwsDirectoryServiceGroupsApi,
    UpdateTypeAwsDirectoryServiceGroupsApiOrStr,
)
from .update_type_aws_directory_service_operations_api import (
    UpdateTypeAwsDirectoryServiceOperationsApi,
    UpdateTypeAwsDirectoryServiceOperationsApiOrStr,
)
from .update_type_update_directory_setup_request import (
    UpdateTypeUpdateDirectorySetupRequest,
    UpdateTypeUpdateDirectorySetupRequestOrStr,
)
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_add_ip_routes import XAmzTargetAddIpRoutes, XAmzTargetAddIpRoutesOrStr
from .x_amz_target_add_region import XAmzTargetAddRegion, XAmzTargetAddRegionOrStr
from .x_amz_target_add_tags_to_resource import XAmzTargetAddTagsToResource, XAmzTargetAddTagsToResourceOrStr
from .x_amz_target_aws_directory_service_aws_directory_service_api import (
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi,
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr,
)
from .x_amz_target_aws_directory_service_ca_enrollment_policy_api import (
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi,
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr,
)
from .x_amz_target_aws_directory_service_directory_data_access_api import (
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi,
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr,
)
from .x_amz_target_cancel_schema_extension import XAmzTargetCancelSchemaExtension, XAmzTargetCancelSchemaExtensionOrStr
from .x_amz_target_connect_directory import XAmzTargetConnectDirectory, XAmzTargetConnectDirectoryOrStr
from .x_amz_target_create_alias import XAmzTargetCreateAlias, XAmzTargetCreateAliasOrStr
from .x_amz_target_create_computer import XAmzTargetCreateComputer, XAmzTargetCreateComputerOrStr
from .x_amz_target_create_conditional_forwarder import (
    XAmzTargetCreateConditionalForwarder,
    XAmzTargetCreateConditionalForwarderOrStr,
)
from .x_amz_target_create_directory import XAmzTargetCreateDirectory, XAmzTargetCreateDirectoryOrStr
from .x_amz_target_create_hybrid_ad import XAmzTargetCreateHybridAd, XAmzTargetCreateHybridAdOrStr
from .x_amz_target_create_log_subscription import XAmzTargetCreateLogSubscription, XAmzTargetCreateLogSubscriptionOrStr
from .x_amz_target_create_microsoft_ad import XAmzTargetCreateMicrosoftAd, XAmzTargetCreateMicrosoftAdOrStr
from .x_amz_target_create_snapshot import XAmzTargetCreateSnapshot, XAmzTargetCreateSnapshotOrStr
from .x_amz_target_create_trust import XAmzTargetCreateTrust, XAmzTargetCreateTrustOrStr
from .x_amz_target_delete_conditional_forwarder import (
    XAmzTargetDeleteConditionalForwarder,
    XAmzTargetDeleteConditionalForwarderOrStr,
)
from .x_amz_target_delete_directory import XAmzTargetDeleteDirectory, XAmzTargetDeleteDirectoryOrStr
from .x_amz_target_delete_log_subscription import XAmzTargetDeleteLogSubscription, XAmzTargetDeleteLogSubscriptionOrStr
from .x_amz_target_delete_snapshot import XAmzTargetDeleteSnapshot, XAmzTargetDeleteSnapshotOrStr
from .x_amz_target_delete_trust import XAmzTargetDeleteTrust, XAmzTargetDeleteTrustOrStr
from .x_amz_target_deregister_certificate import XAmzTargetDeregisterCertificate, XAmzTargetDeregisterCertificateOrStr
from .x_amz_target_deregister_event_topic import XAmzTargetDeregisterEventTopic, XAmzTargetDeregisterEventTopicOrStr
from .x_amz_target_describe_ad_assessment import XAmzTargetDescribeAdAssessment, XAmzTargetDescribeAdAssessmentOrStr
from .x_amz_target_describe_certificate import XAmzTargetDescribeCertificate, XAmzTargetDescribeCertificateOrStr
from .x_amz_target_describe_client_authentication_settings import (
    XAmzTargetDescribeClientAuthenticationSettings,
    XAmzTargetDescribeClientAuthenticationSettingsOrStr,
)
from .x_amz_target_describe_conditional_forwarders import (
    XAmzTargetDescribeConditionalForwarders,
    XAmzTargetDescribeConditionalForwardersOrStr,
)
from .x_amz_target_describe_directories import XAmzTargetDescribeDirectories, XAmzTargetDescribeDirectoriesOrStr
from .x_amz_target_describe_domain_controllers import (
    XAmzTargetDescribeDomainControllers,
    XAmzTargetDescribeDomainControllersOrStr,
)
from .x_amz_target_describe_event_topics import XAmzTargetDescribeEventTopics, XAmzTargetDescribeEventTopicsOrStr
from .x_amz_target_describe_hybrid_ad_update import (
    XAmzTargetDescribeHybridAdUpdate,
    XAmzTargetDescribeHybridAdUpdateOrStr,
)
from .x_amz_target_describe_ldaps_settings import XAmzTargetDescribeLdapsSettings, XAmzTargetDescribeLdapsSettingsOrStr
from .x_amz_target_describe_regions import XAmzTargetDescribeRegions, XAmzTargetDescribeRegionsOrStr
from .x_amz_target_describe_settings import XAmzTargetDescribeSettings, XAmzTargetDescribeSettingsOrStr
from .x_amz_target_describe_shared_directories import (
    XAmzTargetDescribeSharedDirectories,
    XAmzTargetDescribeSharedDirectoriesOrStr,
)
from .x_amz_target_describe_snapshots import XAmzTargetDescribeSnapshots, XAmzTargetDescribeSnapshotsOrStr
from .x_amz_target_describe_trusts import XAmzTargetDescribeTrusts, XAmzTargetDescribeTrustsOrStr
from .x_amz_target_describe_update_directory import (
    XAmzTargetDescribeUpdateDirectory,
    XAmzTargetDescribeUpdateDirectoryOrStr,
)
from .x_amz_target_disable_ca_enrollment_policy import (
    XAmzTargetDisableCaEnrollmentPolicy,
    XAmzTargetDisableCaEnrollmentPolicyOrStr,
)
from .x_amz_target_disable_client_authentication import (
    XAmzTargetDisableClientAuthentication,
    XAmzTargetDisableClientAuthenticationOrStr,
)
from .x_amz_target_disable_directory_data_access import (
    XAmzTargetDisableDirectoryDataAccess,
    XAmzTargetDisableDirectoryDataAccessOrStr,
)
from .x_amz_target_disable_ldaps import XAmzTargetDisableLdaps, XAmzTargetDisableLdapsOrStr
from .x_amz_target_disable_radius import XAmzTargetDisableRadius, XAmzTargetDisableRadiusOrStr
from .x_amz_target_disable_sso import XAmzTargetDisableSso, XAmzTargetDisableSsoOrStr
from .x_amz_target_enable_ca_enrollment_policy import (
    XAmzTargetEnableCaEnrollmentPolicy,
    XAmzTargetEnableCaEnrollmentPolicyOrStr,
)
from .x_amz_target_enable_client_authentication import (
    XAmzTargetEnableClientAuthentication,
    XAmzTargetEnableClientAuthenticationOrStr,
)
from .x_amz_target_enable_directory_data_access import (
    XAmzTargetEnableDirectoryDataAccess,
    XAmzTargetEnableDirectoryDataAccessOrStr,
)
from .x_amz_target_enable_ldaps import XAmzTargetEnableLdaps, XAmzTargetEnableLdapsOrStr
from .x_amz_target_enable_radius import XAmzTargetEnableRadius, XAmzTargetEnableRadiusOrStr
from .x_amz_target_enable_sso import XAmzTargetEnableSso, XAmzTargetEnableSsoOrStr
from .x_amz_target_get_directory_limits import XAmzTargetGetDirectoryLimits, XAmzTargetGetDirectoryLimitsOrStr
from .x_amz_target_get_snapshot_limits import XAmzTargetGetSnapshotLimits, XAmzTargetGetSnapshotLimitsOrStr
from .x_amz_target_list_ad_assessments import XAmzTargetListAdAssessments, XAmzTargetListAdAssessmentsOrStr
from .x_amz_target_list_certificates import XAmzTargetListCertificates, XAmzTargetListCertificatesOrStr
from .x_amz_target_list_ip_routes import XAmzTargetListIpRoutes, XAmzTargetListIpRoutesOrStr
from .x_amz_target_list_log_subscriptions import XAmzTargetListLogSubscriptions, XAmzTargetListLogSubscriptionsOrStr
from .x_amz_target_list_schema_extensions import XAmzTargetListSchemaExtensions, XAmzTargetListSchemaExtensionsOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_register_certificate import XAmzTargetRegisterCertificate, XAmzTargetRegisterCertificateOrStr
from .x_amz_target_register_event_topic import XAmzTargetRegisterEventTopic, XAmzTargetRegisterEventTopicOrStr
from .x_amz_target_reject_shared_directory import XAmzTargetRejectSharedDirectory, XAmzTargetRejectSharedDirectoryOrStr
from .x_amz_target_remove_ip_routes import XAmzTargetRemoveIpRoutes, XAmzTargetRemoveIpRoutesOrStr
from .x_amz_target_remove_region import XAmzTargetRemoveRegion, XAmzTargetRemoveRegionOrStr
from .x_amz_target_remove_tags_from_resource import (
    XAmzTargetRemoveTagsFromResource,
    XAmzTargetRemoveTagsFromResourceOrStr,
)
from .x_amz_target_reset_user_password import XAmzTargetResetUserPassword, XAmzTargetResetUserPasswordOrStr
from .x_amz_target_restore_from_snapshot import XAmzTargetRestoreFromSnapshot, XAmzTargetRestoreFromSnapshotOrStr
from .x_amz_target_share_directory import XAmzTargetShareDirectory, XAmzTargetShareDirectoryOrStr
from .x_amz_target_start_ad_assessment import XAmzTargetStartAdAssessment, XAmzTargetStartAdAssessmentOrStr
from .x_amz_target_start_schema_extension import XAmzTargetStartSchemaExtension, XAmzTargetStartSchemaExtensionOrStr
from .x_amz_target_unshare_directory import XAmzTargetUnshareDirectory, XAmzTargetUnshareDirectoryOrStr
from .x_amz_target_update_conditional_forwarder import (
    XAmzTargetUpdateConditionalForwarder,
    XAmzTargetUpdateConditionalForwarderOrStr,
)
from .x_amz_target_update_directory_setup import XAmzTargetUpdateDirectorySetup, XAmzTargetUpdateDirectorySetupOrStr
from .x_amz_target_update_hybrid_ad import XAmzTargetUpdateHybridAd, XAmzTargetUpdateHybridAdOrStr
from .x_amz_target_update_number_of_domain_controllers import (
    XAmzTargetUpdateNumberOfDomainControllers,
    XAmzTargetUpdateNumberOfDomainControllersOrStr,
)
from .x_amz_target_update_radius import XAmzTargetUpdateRadius, XAmzTargetUpdateRadiusOrStr
from .x_amz_target_update_settings import XAmzTargetUpdateSettings, XAmzTargetUpdateSettingsOrStr
from .x_amz_target_update_trust import XAmzTargetUpdateTrust, XAmzTargetUpdateTrustOrStr
from .x_amz_target_verify_trust import XAmzTargetVerifyTrust, XAmzTargetVerifyTrustOrStr

__all__ = [
    "AuthenticationProtocol",
    "AuthenticationProtocolOrStr",
    "CaEnrollmentPolicyStatus",
    "CaEnrollmentPolicyStatusOrStr",
    "DataAccessStatus",
    "DataAccessStatusOrStr",
    "DirectorySize",
    "DirectorySizeOrStr",
    "Edition",
    "EditionDirectoryDescription",
    "EditionDirectoryDescriptionOrStr",
    "EditionOrStr",
    "GroupScope",
    "GroupScopeGroup",
    "GroupScopeGroupOrStr",
    "GroupScopeGroupsCreateGroupRequest",
    "GroupScopeGroupsCreateGroupRequestOrStr",
    "GroupScopeOrStr",
    "GroupType",
    "GroupTypeOrStr",
    "IpRouteStatusMsg",
    "IpRouteStatusMsgOrStr",
    "LdapsStatus",
    "LdapsStatusOrStr",
    "MemberType",
    "MemberTypeOrStr",
    "NetworkType",
    "NetworkTypeCreateDirectoryRequest",
    "NetworkTypeCreateDirectoryRequestOrStr",
    "NetworkTypeCreateMicrosoftAdRequest",
    "NetworkTypeCreateMicrosoftAdRequestOrStr",
    "NetworkTypeDirectoryDescription",
    "NetworkTypeDirectoryDescriptionOrStr",
    "NetworkTypeNetworkUpdateSettings",
    "NetworkTypeNetworkUpdateSettingsOrStr",
    "NetworkTypeOrStr",
    "NetworkTypeOwnerDirectoryDescription",
    "NetworkTypeOwnerDirectoryDescriptionOrStr",
    "OsVersion",
    "OsVersionOrStr",
    "OsVersionOsUpdateSettings",
    "OsVersionOsUpdateSettingsOrStr",
    "RadiusStatus",
    "RadiusStatusOrStr",
    "RadiusStatusOwnerDirectoryDescription",
    "RadiusStatusOwnerDirectoryDescriptionOrStr",
    "Reason",
    "ReasonIamauth",
    "ReasonIamauthOrStr",
    "ReasonOrStr",
    "RegionType",
    "RegionTypeOrStr",
    "ReplicationScope",
    "ReplicationScopeOrStr",
    "RequestDetailedStatus",
    "RequestDetailedStatusOrStr",
    "RequestStatus",
    "RequestStatusOrStr",
    "SchemaExtensionStatus",
    "SchemaExtensionStatusOrStr",
    "SelectiveAuth",
    "SelectiveAuthOrStr",
    "SelectiveAuthTrust",
    "SelectiveAuthTrustOrStr",
    "SelectiveAuthUpdateTrustRequest",
    "SelectiveAuthUpdateTrustRequestOrStr",
    "ShareMethod",
    "ShareMethodOrStr",
    "ShareMethodShareDirectoryRequest",
    "ShareMethodShareDirectoryRequestOrStr",
    "ShareStatus",
    "ShareStatusOrStr",
    "Size",
    "SizeDirectoryDescription",
    "SizeDirectoryDescriptionOrStr",
    "SizeOrStr",
    "Stage",
    "StageOrStr",
    "State",
    "StateOrStr",
    "Status",
    "StatusAwsDirectoryServiceOperationsApi",
    "StatusAwsDirectoryServiceOperationsApiOrStr",
    "StatusDescribeSettingsRequest",
    "StatusDescribeSettingsRequestOrStr",
    "StatusDomainController",
    "StatusDomainControllerOrStr",
    "StatusEventTopic",
    "StatusEventTopicOrStr",
    "StatusOrStr",
    "StatusRegionDescription",
    "StatusRegionDescriptionOrStr",
    "StatusSnapshot",
    "StatusSnapshotOrStr",
    "StatusUpdateInfoEntry",
    "StatusUpdateInfoEntryOrStr",
    "TrustDirection",
    "TrustDirectionOrStr",
    "TrustDirectionTrust",
    "TrustDirectionTrustOrStr",
    "TrustState",
    "TrustStateOrStr",
    "TrustType",
    "TrustTypeOrStr",
    "Type",
    "TypeClientAuthenticationSettingInfo",
    "TypeClientAuthenticationSettingInfoOrStr",
    "TypeDescribeClientAuthenticationSettingsRequest",
    "TypeDescribeClientAuthenticationSettingsRequestOrStr",
    "TypeDescribeLdapsSettingsRequest",
    "TypeDescribeLdapsSettingsRequestOrStr",
    "TypeDirectoryDescription",
    "TypeDirectoryDescriptionOrStr",
    "TypeDisableClientAuthenticationRequest",
    "TypeDisableClientAuthenticationRequestOrStr",
    "TypeEnableClientAuthenticationRequest",
    "TypeEnableClientAuthenticationRequestOrStr",
    "TypeOrStr",
    "TypeSnapshot",
    "TypeSnapshotOrStr",
    "UpdateType",
    "UpdateTypeAwsDirectoryServiceGroupsApi",
    "UpdateTypeAwsDirectoryServiceGroupsApiOrStr",
    "UpdateTypeAwsDirectoryServiceOperationsApi",
    "UpdateTypeAwsDirectoryServiceOperationsApiOrStr",
    "UpdateTypeOrStr",
    "UpdateTypeUpdateDirectorySetupRequest",
    "UpdateTypeUpdateDirectorySetupRequestOrStr",
    "XAmzTarget",
    "XAmzTargetAddIpRoutes",
    "XAmzTargetAddIpRoutesOrStr",
    "XAmzTargetAddRegion",
    "XAmzTargetAddRegionOrStr",
    "XAmzTargetAddTagsToResource",
    "XAmzTargetAddTagsToResourceOrStr",
    "XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi",
    "XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr",
    "XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi",
    "XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr",
    "XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi",
    "XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr",
    "XAmzTargetCancelSchemaExtension",
    "XAmzTargetCancelSchemaExtensionOrStr",
    "XAmzTargetConnectDirectory",
    "XAmzTargetConnectDirectoryOrStr",
    "XAmzTargetCreateAlias",
    "XAmzTargetCreateAliasOrStr",
    "XAmzTargetCreateComputer",
    "XAmzTargetCreateComputerOrStr",
    "XAmzTargetCreateConditionalForwarder",
    "XAmzTargetCreateConditionalForwarderOrStr",
    "XAmzTargetCreateDirectory",
    "XAmzTargetCreateDirectoryOrStr",
    "XAmzTargetCreateHybridAd",
    "XAmzTargetCreateHybridAdOrStr",
    "XAmzTargetCreateLogSubscription",
    "XAmzTargetCreateLogSubscriptionOrStr",
    "XAmzTargetCreateMicrosoftAd",
    "XAmzTargetCreateMicrosoftAdOrStr",
    "XAmzTargetCreateSnapshot",
    "XAmzTargetCreateSnapshotOrStr",
    "XAmzTargetCreateTrust",
    "XAmzTargetCreateTrustOrStr",
    "XAmzTargetDeleteConditionalForwarder",
    "XAmzTargetDeleteConditionalForwarderOrStr",
    "XAmzTargetDeleteDirectory",
    "XAmzTargetDeleteDirectoryOrStr",
    "XAmzTargetDeleteLogSubscription",
    "XAmzTargetDeleteLogSubscriptionOrStr",
    "XAmzTargetDeleteSnapshot",
    "XAmzTargetDeleteSnapshotOrStr",
    "XAmzTargetDeleteTrust",
    "XAmzTargetDeleteTrustOrStr",
    "XAmzTargetDeregisterCertificate",
    "XAmzTargetDeregisterCertificateOrStr",
    "XAmzTargetDeregisterEventTopic",
    "XAmzTargetDeregisterEventTopicOrStr",
    "XAmzTargetDescribeAdAssessment",
    "XAmzTargetDescribeAdAssessmentOrStr",
    "XAmzTargetDescribeCertificate",
    "XAmzTargetDescribeCertificateOrStr",
    "XAmzTargetDescribeClientAuthenticationSettings",
    "XAmzTargetDescribeClientAuthenticationSettingsOrStr",
    "XAmzTargetDescribeConditionalForwarders",
    "XAmzTargetDescribeConditionalForwardersOrStr",
    "XAmzTargetDescribeDirectories",
    "XAmzTargetDescribeDirectoriesOrStr",
    "XAmzTargetDescribeDomainControllers",
    "XAmzTargetDescribeDomainControllersOrStr",
    "XAmzTargetDescribeEventTopics",
    "XAmzTargetDescribeEventTopicsOrStr",
    "XAmzTargetDescribeHybridAdUpdate",
    "XAmzTargetDescribeHybridAdUpdateOrStr",
    "XAmzTargetDescribeLdapsSettings",
    "XAmzTargetDescribeLdapsSettingsOrStr",
    "XAmzTargetDescribeRegions",
    "XAmzTargetDescribeRegionsOrStr",
    "XAmzTargetDescribeSettings",
    "XAmzTargetDescribeSettingsOrStr",
    "XAmzTargetDescribeSharedDirectories",
    "XAmzTargetDescribeSharedDirectoriesOrStr",
    "XAmzTargetDescribeSnapshots",
    "XAmzTargetDescribeSnapshotsOrStr",
    "XAmzTargetDescribeTrusts",
    "XAmzTargetDescribeTrustsOrStr",
    "XAmzTargetDescribeUpdateDirectory",
    "XAmzTargetDescribeUpdateDirectoryOrStr",
    "XAmzTargetDisableCaEnrollmentPolicy",
    "XAmzTargetDisableCaEnrollmentPolicyOrStr",
    "XAmzTargetDisableClientAuthentication",
    "XAmzTargetDisableClientAuthenticationOrStr",
    "XAmzTargetDisableDirectoryDataAccess",
    "XAmzTargetDisableDirectoryDataAccessOrStr",
    "XAmzTargetDisableLdaps",
    "XAmzTargetDisableLdapsOrStr",
    "XAmzTargetDisableRadius",
    "XAmzTargetDisableRadiusOrStr",
    "XAmzTargetDisableSso",
    "XAmzTargetDisableSsoOrStr",
    "XAmzTargetEnableCaEnrollmentPolicy",
    "XAmzTargetEnableCaEnrollmentPolicyOrStr",
    "XAmzTargetEnableClientAuthentication",
    "XAmzTargetEnableClientAuthenticationOrStr",
    "XAmzTargetEnableDirectoryDataAccess",
    "XAmzTargetEnableDirectoryDataAccessOrStr",
    "XAmzTargetEnableLdaps",
    "XAmzTargetEnableLdapsOrStr",
    "XAmzTargetEnableRadius",
    "XAmzTargetEnableRadiusOrStr",
    "XAmzTargetEnableSso",
    "XAmzTargetEnableSsoOrStr",
    "XAmzTargetGetDirectoryLimits",
    "XAmzTargetGetDirectoryLimitsOrStr",
    "XAmzTargetGetSnapshotLimits",
    "XAmzTargetGetSnapshotLimitsOrStr",
    "XAmzTargetListAdAssessments",
    "XAmzTargetListAdAssessmentsOrStr",
    "XAmzTargetListCertificates",
    "XAmzTargetListCertificatesOrStr",
    "XAmzTargetListIpRoutes",
    "XAmzTargetListIpRoutesOrStr",
    "XAmzTargetListLogSubscriptions",
    "XAmzTargetListLogSubscriptionsOrStr",
    "XAmzTargetListSchemaExtensions",
    "XAmzTargetListSchemaExtensionsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetRegisterCertificate",
    "XAmzTargetRegisterCertificateOrStr",
    "XAmzTargetRegisterEventTopic",
    "XAmzTargetRegisterEventTopicOrStr",
    "XAmzTargetRejectSharedDirectory",
    "XAmzTargetRejectSharedDirectoryOrStr",
    "XAmzTargetRemoveIpRoutes",
    "XAmzTargetRemoveIpRoutesOrStr",
    "XAmzTargetRemoveRegion",
    "XAmzTargetRemoveRegionOrStr",
    "XAmzTargetRemoveTagsFromResource",
    "XAmzTargetRemoveTagsFromResourceOrStr",
    "XAmzTargetResetUserPassword",
    "XAmzTargetResetUserPasswordOrStr",
    "XAmzTargetRestoreFromSnapshot",
    "XAmzTargetRestoreFromSnapshotOrStr",
    "XAmzTargetShareDirectory",
    "XAmzTargetShareDirectoryOrStr",
    "XAmzTargetStartAdAssessment",
    "XAmzTargetStartAdAssessmentOrStr",
    "XAmzTargetStartSchemaExtension",
    "XAmzTargetStartSchemaExtensionOrStr",
    "XAmzTargetUnshareDirectory",
    "XAmzTargetUnshareDirectoryOrStr",
    "XAmzTargetUpdateConditionalForwarder",
    "XAmzTargetUpdateConditionalForwarderOrStr",
    "XAmzTargetUpdateDirectorySetup",
    "XAmzTargetUpdateDirectorySetupOrStr",
    "XAmzTargetUpdateHybridAd",
    "XAmzTargetUpdateHybridAdOrStr",
    "XAmzTargetUpdateNumberOfDomainControllers",
    "XAmzTargetUpdateNumberOfDomainControllersOrStr",
    "XAmzTargetUpdateRadius",
    "XAmzTargetUpdateRadiusOrStr",
    "XAmzTargetUpdateSettings",
    "XAmzTargetUpdateSettingsOrStr",
    "XAmzTargetUpdateTrust",
    "XAmzTargetUpdateTrustOrStr",
    "XAmzTargetVerifyTrust",
    "XAmzTargetVerifyTrustOrStr",
]
