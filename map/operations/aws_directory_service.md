<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsDirectoryService — operations

Accessor: `client.aws_directory_service` · Source: `amazon_directory_service/apis/aws_directory_service.py` · 67 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_directory_service.accept_shared_directory

- **Route**: `POST /#AcceptSharedDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_shared_directory(x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptSharedDirectoryErrorBody]`
- **Error**: `AcceptSharedDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr` | `amazon_directory_service/models/enums/x_amz_target_aws_directory_service_aws_directory_service_api.py` |
| `AcceptSharedDirectoryErrorBody` | `amazon_directory_service/errors/accept_shared_directory_error.py` |

### client.aws_directory_service.add_ip_routes

- **Route**: `POST /#AddIpRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_ip_routes(x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddIpRoutesErrorBody]`
- **Error**: `AddIpRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddIpRoutesOrStr` | `amazon_directory_service/models/enums/x_amz_target_add_ip_routes.py` |
| `AddIpRoutesErrorBody` | `amazon_directory_service/errors/add_ip_routes_error.py` |

### client.aws_directory_service.add_region

- **Route**: `POST /#AddRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_region(x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddRegionErrorBody]`
- **Error**: `AddRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddRegionOrStr` | `amazon_directory_service/models/enums/x_amz_target_add_region.py` |
| `AddRegionErrorBody` | `amazon_directory_service/errors/add_region_error.py` |

### client.aws_directory_service.add_tags_to_resource

- **Route**: `POST /#AddTagsToResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_tags_to_resource(x_amz_target: XAmzTargetAddTagsToResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddTagsToResourceOrStr` | `amazon_directory_service/models/enums/x_amz_target_add_tags_to_resource.py` |
| `AddTagsToResourceErrorBody` | `amazon_directory_service/errors/add_tags_to_resource_error.py` |

### client.aws_directory_service.cancel_schema_extension

- **Route**: `POST /#CancelSchemaExtension`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_schema_extension(x_amz_target: XAmzTargetCancelSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelSchemaExtensionErrorBody]`
- **Error**: `CancelSchemaExtensionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCancelSchemaExtensionOrStr` | `amazon_directory_service/models/enums/x_amz_target_cancel_schema_extension.py` |
| `CancelSchemaExtensionErrorBody` | `amazon_directory_service/errors/cancel_schema_extension_error.py` |

### client.aws_directory_service.connect_directory

- **Route**: `POST /#ConnectDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def connect_directory(x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConnectDirectoryErrorBody]`
- **Error**: `ConnectDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConnectDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_connect_directory.py` |
| `ConnectDirectoryErrorBody` | `amazon_directory_service/errors/connect_directory_error.py` |

### client.aws_directory_service.create_alias

- **Route**: `POST /#CreateAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_alias(x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAliasErrorBody]`
- **Error**: `CreateAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAliasOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_alias.py` |
| `CreateAliasErrorBody` | `amazon_directory_service/errors/create_alias_error.py` |

### client.aws_directory_service.create_computer

- **Route**: `POST /#CreateComputer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_computer(x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateComputerErrorBody]`
- **Error**: `CreateComputerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateComputerOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_computer.py` |
| `CreateComputerErrorBody` | `amazon_directory_service/errors/create_computer_error.py` |

### client.aws_directory_service.create_conditional_forwarder

- **Route**: `POST /#CreateConditionalForwarder`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_conditional_forwarder(x_amz_target: XAmzTargetCreateConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateConditionalForwarderErrorBody]`
- **Error**: `CreateConditionalForwarderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateConditionalForwarderOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_conditional_forwarder.py` |
| `CreateConditionalForwarderErrorBody` | `amazon_directory_service/errors/create_conditional_forwarder_error.py` |

### client.aws_directory_service.create_directory

- **Route**: `POST /#CreateDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_directory(x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDirectoryErrorBody]`
- **Error**: `CreateDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_directory.py` |
| `CreateDirectoryErrorBody` | `amazon_directory_service/errors/create_directory_error.py` |

### client.aws_directory_service.create_log_subscription

- **Route**: `POST /#CreateLogSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_log_subscription(x_amz_target: XAmzTargetCreateLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLogSubscriptionErrorBody]`
- **Error**: `CreateLogSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLogSubscriptionOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_log_subscription.py` |
| `CreateLogSubscriptionErrorBody` | `amazon_directory_service/errors/create_log_subscription_error.py` |

### client.aws_directory_service.create_microsoft_ad

- **Route**: `POST /#CreateMicrosoftAD`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_microsoft_ad(x_amz_target: XAmzTargetCreateMicrosoftAdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateMicrosoftAdErrorBody]`
- **Error**: `CreateMicrosoftAdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateMicrosoftAdOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_microsoft_ad.py` |
| `CreateMicrosoftAdErrorBody` | `amazon_directory_service/errors/create_microsoft_ad_error.py` |

### client.aws_directory_service.create_snapshot

- **Route**: `POST /#CreateSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_snapshot(x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSnapshotErrorBody]`
- **Error**: `CreateSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateSnapshotOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_snapshot.py` |
| `CreateSnapshotErrorBody` | `amazon_directory_service/errors/create_snapshot_error.py` |

### client.aws_directory_service.create_trust

- **Route**: `POST /#CreateTrust`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_trust(x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTrustErrorBody]`
- **Error**: `CreateTrustErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTrustOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_trust.py` |
| `CreateTrustErrorBody` | `amazon_directory_service/errors/create_trust_error.py` |

### client.aws_directory_service.delete_conditional_forwarder

- **Route**: `POST /#DeleteConditionalForwarder`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_conditional_forwarder(x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConditionalForwarderErrorBody]`
- **Error**: `DeleteConditionalForwarderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConditionalForwarderOrStr` | `amazon_directory_service/models/enums/x_amz_target_delete_conditional_forwarder.py` |
| `DeleteConditionalForwarderErrorBody` | `amazon_directory_service/errors/delete_conditional_forwarder_error.py` |

### client.aws_directory_service.delete_directory

- **Route**: `POST /#DeleteDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_directory(x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDirectoryErrorBody]`
- **Error**: `DeleteDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_delete_directory.py` |
| `DeleteDirectoryErrorBody` | `amazon_directory_service/errors/delete_directory_error.py` |

### client.aws_directory_service.delete_log_subscription

- **Route**: `POST /#DeleteLogSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_log_subscription(x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLogSubscriptionErrorBody]`
- **Error**: `DeleteLogSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLogSubscriptionOrStr` | `amazon_directory_service/models/enums/x_amz_target_delete_log_subscription.py` |
| `DeleteLogSubscriptionErrorBody` | `amazon_directory_service/errors/delete_log_subscription_error.py` |

### client.aws_directory_service.delete_snapshot

- **Route**: `POST /#DeleteSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_snapshot(x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSnapshotErrorBody]`
- **Error**: `DeleteSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSnapshotOrStr` | `amazon_directory_service/models/enums/x_amz_target_delete_snapshot.py` |
| `DeleteSnapshotErrorBody` | `amazon_directory_service/errors/delete_snapshot_error.py` |

### client.aws_directory_service.delete_trust

- **Route**: `POST /#DeleteTrust`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_trust(x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrustErrorBody]`
- **Error**: `DeleteTrustErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTrustOrStr` | `amazon_directory_service/models/enums/x_amz_target_delete_trust.py` |
| `DeleteTrustErrorBody` | `amazon_directory_service/errors/delete_trust_error.py` |

### client.aws_directory_service.deregister_certificate

- **Route**: `POST /#DeregisterCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_certificate(x_amz_target: XAmzTargetDeregisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterCertificateErrorBody]`
- **Error**: `DeregisterCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterCertificateOrStr` | `amazon_directory_service/models/enums/x_amz_target_deregister_certificate.py` |
| `DeregisterCertificateErrorBody` | `amazon_directory_service/errors/deregister_certificate_error.py` |

### client.aws_directory_service.deregister_event_topic

- **Route**: `POST /#DeregisterEventTopic`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_event_topic(x_amz_target: XAmzTargetDeregisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterEventTopicErrorBody]`
- **Error**: `DeregisterEventTopicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterEventTopicOrStr` | `amazon_directory_service/models/enums/x_amz_target_deregister_event_topic.py` |
| `DeregisterEventTopicErrorBody` | `amazon_directory_service/errors/deregister_event_topic_error.py` |

### client.aws_directory_service.describe_certificate

- **Route**: `POST /#DescribeCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_certificate(x_amz_target: XAmzTargetDescribeCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCertificateErrorBody]`
- **Error**: `DescribeCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCertificateOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_certificate.py` |
| `DescribeCertificateErrorBody` | `amazon_directory_service/errors/describe_certificate_error.py` |

### client.aws_directory_service.describe_client_authentication_settings

- **Route**: `POST /#DescribeClientAuthenticationSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_authentication_settings(x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeClientAuthenticationSettingsErrorBody]`
- **Error**: `DescribeClientAuthenticationSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeClientAuthenticationSettingsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_client_authentication_settings.py` |
| `DescribeClientAuthenticationSettingsErrorBody` | `amazon_directory_service/errors/describe_client_authentication_settings_error.py` |

### client.aws_directory_service.describe_conditional_forwarders

- **Route**: `POST /#DescribeConditionalForwarders`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_conditional_forwarders(x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConditionalForwardersErrorBody]`
- **Error**: `DescribeConditionalForwardersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConditionalForwardersOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_conditional_forwarders.py` |
| `DescribeConditionalForwardersErrorBody` | `amazon_directory_service/errors/describe_conditional_forwarders_error.py` |

### client.aws_directory_service.describe_directories

- **Route**: `POST /#DescribeDirectories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_directories(x_amz_target: XAmzTargetDescribeDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectoriesErrorBody]`
- **Error**: `DescribeDirectoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDirectoriesOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_directories.py` |
| `DescribeDirectoriesErrorBody` | `amazon_directory_service/errors/describe_directories_error.py` |

### client.aws_directory_service.describe_domain_controllers

- **Route**: `POST /#DescribeDomainControllers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_domain_controllers(x_amz_target: XAmzTargetDescribeDomainControllersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDomainControllersErrorBody]`
- **Error**: `DescribeDomainControllersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDomainControllersOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_domain_controllers.py` |
| `DescribeDomainControllersErrorBody` | `amazon_directory_service/errors/describe_domain_controllers_error.py` |

### client.aws_directory_service.describe_event_topics

- **Route**: `POST /#DescribeEventTopics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_event_topics(x_amz_target: XAmzTargetDescribeEventTopicsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventTopicsErrorBody]`
- **Error**: `DescribeEventTopicsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventTopicsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_event_topics.py` |
| `DescribeEventTopicsErrorBody` | `amazon_directory_service/errors/describe_event_topics_error.py` |

### client.aws_directory_service.describe_ldaps_settings

- **Route**: `POST /#DescribeLDAPSSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ldaps_settings(x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLdapsSettingsErrorBody]`
- **Error**: `DescribeLdapsSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLdapsSettingsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_ldaps_settings.py` |
| `DescribeLdapsSettingsErrorBody` | `amazon_directory_service/errors/describe_ldaps_settings_error.py` |

### client.aws_directory_service.describe_regions

- **Route**: `POST /#DescribeRegions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_regions(x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRegionsErrorBody]`
- **Error**: `DescribeRegionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRegionsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_regions.py` |
| `DescribeRegionsErrorBody` | `amazon_directory_service/errors/describe_regions_error.py` |

### client.aws_directory_service.describe_settings

- **Route**: `POST /#DescribeSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_settings(x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSettingsErrorBody]`
- **Error**: `DescribeSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSettingsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_settings.py` |
| `DescribeSettingsErrorBody` | `amazon_directory_service/errors/describe_settings_error.py` |

### client.aws_directory_service.describe_shared_directories

- **Route**: `POST /#DescribeSharedDirectories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_shared_directories(x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSharedDirectoriesErrorBody]`
- **Error**: `DescribeSharedDirectoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSharedDirectoriesOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_shared_directories.py` |
| `DescribeSharedDirectoriesErrorBody` | `amazon_directory_service/errors/describe_shared_directories_error.py` |

### client.aws_directory_service.describe_snapshots

- **Route**: `POST /#DescribeSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_snapshots(x_amz_target: XAmzTargetDescribeSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSnapshotsErrorBody]`
- **Error**: `DescribeSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSnapshotsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_snapshots.py` |
| `DescribeSnapshotsErrorBody` | `amazon_directory_service/errors/describe_snapshots_error.py` |

### client.aws_directory_service.describe_trusts

- **Route**: `POST /#DescribeTrusts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_trusts(x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrustsErrorBody]`
- **Error**: `DescribeTrustsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTrustsOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_trusts.py` |
| `DescribeTrustsErrorBody` | `amazon_directory_service/errors/describe_trusts_error.py` |

### client.aws_directory_service.describe_update_directory

- **Route**: `POST /#DescribeUpdateDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_update_directory(x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUpdateDirectoryErrorBody]`
- **Error**: `DescribeUpdateDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUpdateDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_update_directory.py` |
| `DescribeUpdateDirectoryErrorBody` | `amazon_directory_service/errors/describe_update_directory_error.py` |

### client.aws_directory_service.disable_client_authentication

- **Route**: `POST /#DisableClientAuthentication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_client_authentication(x_amz_target: XAmzTargetDisableClientAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableClientAuthenticationErrorBody]`
- **Error**: `DisableClientAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableClientAuthenticationOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_client_authentication.py` |
| `DisableClientAuthenticationErrorBody` | `amazon_directory_service/errors/disable_client_authentication_error.py` |

### client.aws_directory_service.disable_ldaps

- **Route**: `POST /#DisableLDAPS`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_ldaps(x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableLdapsErrorBody]`
- **Error**: `DisableLdapsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableLdapsOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_ldaps.py` |
| `DisableLdapsErrorBody` | `amazon_directory_service/errors/disable_ldaps_error.py` |

### client.aws_directory_service.disable_radius

- **Route**: `POST /#DisableRadius`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_radius(x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableRadiusErrorBody]`
- **Error**: `DisableRadiusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableRadiusOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_radius.py` |
| `DisableRadiusErrorBody` | `amazon_directory_service/errors/disable_radius_error.py` |

### client.aws_directory_service.disable_sso

- **Route**: `POST /#DisableSso`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_sso(x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableSsoErrorBody]`
- **Error**: `DisableSsoErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableSsoOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_sso.py` |
| `DisableSsoErrorBody` | `amazon_directory_service/errors/disable_sso_error.py` |

### client.aws_directory_service.enable_client_authentication

- **Route**: `POST /#EnableClientAuthentication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_client_authentication(x_amz_target: XAmzTargetEnableClientAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableClientAuthenticationErrorBody]`
- **Error**: `EnableClientAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableClientAuthenticationOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_client_authentication.py` |
| `EnableClientAuthenticationErrorBody` | `amazon_directory_service/errors/enable_client_authentication_error.py` |

### client.aws_directory_service.enable_ldaps

- **Route**: `POST /#EnableLDAPS`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ldaps(x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableLdapsErrorBody]`
- **Error**: `EnableLdapsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableLdapsOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_ldaps.py` |
| `EnableLdapsErrorBody` | `amazon_directory_service/errors/enable_ldaps_error.py` |

### client.aws_directory_service.enable_radius

- **Route**: `POST /#EnableRadius`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_radius(x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableRadiusErrorBody]`
- **Error**: `EnableRadiusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableRadiusOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_radius.py` |
| `EnableRadiusErrorBody` | `amazon_directory_service/errors/enable_radius_error.py` |

### client.aws_directory_service.enable_sso

- **Route**: `POST /#EnableSso`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_sso(x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableSsoErrorBody]`
- **Error**: `EnableSsoErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableSsoOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_sso.py` |
| `EnableSsoErrorBody` | `amazon_directory_service/errors/enable_sso_error.py` |

### client.aws_directory_service.get_directory_limits

- **Route**: `POST /#GetDirectoryLimits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_directory_limits(x_amz_target: XAmzTargetGetDirectoryLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDirectoryLimitsErrorBody]`
- **Error**: `GetDirectoryLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDirectoryLimitsOrStr` | `amazon_directory_service/models/enums/x_amz_target_get_directory_limits.py` |
| `GetDirectoryLimitsErrorBody` | `amazon_directory_service/errors/get_directory_limits_error.py` |

### client.aws_directory_service.get_snapshot_limits

- **Route**: `POST /#GetSnapshotLimits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_snapshot_limits(x_amz_target: XAmzTargetGetSnapshotLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSnapshotLimitsErrorBody]`
- **Error**: `GetSnapshotLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSnapshotLimitsOrStr` | `amazon_directory_service/models/enums/x_amz_target_get_snapshot_limits.py` |
| `GetSnapshotLimitsErrorBody` | `amazon_directory_service/errors/get_snapshot_limits_error.py` |

### client.aws_directory_service.list_certificates

- **Route**: `POST /#ListCertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_certificates(x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCertificatesErrorBody]`
- **Error**: `ListCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCertificatesOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_certificates.py` |
| `ListCertificatesErrorBody` | `amazon_directory_service/errors/list_certificates_error.py` |

### client.aws_directory_service.list_ip_routes

- **Route**: `POST /#ListIpRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ip_routes(x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIpRoutesErrorBody]`
- **Error**: `ListIpRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIpRoutesOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_ip_routes.py` |
| `ListIpRoutesErrorBody` | `amazon_directory_service/errors/list_ip_routes_error.py` |

### client.aws_directory_service.list_log_subscriptions

- **Route**: `POST /#ListLogSubscriptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_log_subscriptions(x_amz_target: XAmzTargetListLogSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLogSubscriptionsErrorBody]`
- **Error**: `ListLogSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLogSubscriptionsOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_log_subscriptions.py` |
| `ListLogSubscriptionsErrorBody` | `amazon_directory_service/errors/list_log_subscriptions_error.py` |

### client.aws_directory_service.list_schema_extensions

- **Route**: `POST /#ListSchemaExtensions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_schema_extensions(x_amz_target: XAmzTargetListSchemaExtensionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSchemaExtensionsErrorBody]`
- **Error**: `ListSchemaExtensionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSchemaExtensionsOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_schema_extensions.py` |
| `ListSchemaExtensionsErrorBody` | `amazon_directory_service/errors/list_schema_extensions_error.py` |

### client.aws_directory_service.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_directory_service/errors/list_tags_for_resource_error.py` |

### client.aws_directory_service.register_certificate

- **Route**: `POST /#RegisterCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_certificate(x_amz_target: XAmzTargetRegisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterCertificateErrorBody]`
- **Error**: `RegisterCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterCertificateOrStr` | `amazon_directory_service/models/enums/x_amz_target_register_certificate.py` |
| `RegisterCertificateErrorBody` | `amazon_directory_service/errors/register_certificate_error.py` |

### client.aws_directory_service.register_event_topic

- **Route**: `POST /#RegisterEventTopic`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_event_topic(x_amz_target: XAmzTargetRegisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterEventTopicErrorBody]`
- **Error**: `RegisterEventTopicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterEventTopicOrStr` | `amazon_directory_service/models/enums/x_amz_target_register_event_topic.py` |
| `RegisterEventTopicErrorBody` | `amazon_directory_service/errors/register_event_topic_error.py` |

### client.aws_directory_service.reject_shared_directory

- **Route**: `POST /#RejectSharedDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_shared_directory(x_amz_target: XAmzTargetRejectSharedDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RejectSharedDirectoryErrorBody]`
- **Error**: `RejectSharedDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRejectSharedDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_reject_shared_directory.py` |
| `RejectSharedDirectoryErrorBody` | `amazon_directory_service/errors/reject_shared_directory_error.py` |

### client.aws_directory_service.remove_ip_routes

- **Route**: `POST /#RemoveIpRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_ip_routes(x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveIpRoutesErrorBody]`
- **Error**: `RemoveIpRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveIpRoutesOrStr` | `amazon_directory_service/models/enums/x_amz_target_remove_ip_routes.py` |
| `RemoveIpRoutesErrorBody` | `amazon_directory_service/errors/remove_ip_routes_error.py` |

### client.aws_directory_service.remove_region

- **Route**: `POST /#RemoveRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_region(x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveRegionErrorBody]`
- **Error**: `RemoveRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveRegionOrStr` | `amazon_directory_service/models/enums/x_amz_target_remove_region.py` |
| `RemoveRegionErrorBody` | `amazon_directory_service/errors/remove_region_error.py` |

### client.aws_directory_service.remove_tags_from_resource

- **Route**: `POST /#RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsFromResourceOrStr` | `amazon_directory_service/models/enums/x_amz_target_remove_tags_from_resource.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_directory_service/errors/remove_tags_from_resource_error.py` |

### client.aws_directory_service.reset_user_password

- **Route**: `POST /#ResetUserPassword`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_user_password(x_amz_target: XAmzTargetResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetUserPasswordErrorBody]`
- **Error**: `ResetUserPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResetUserPasswordOrStr` | `amazon_directory_service/models/enums/x_amz_target_reset_user_password.py` |
| `ResetUserPasswordErrorBody` | `amazon_directory_service/errors/reset_user_password_error.py` |

### client.aws_directory_service.restore_from_snapshot

- **Route**: `POST /#RestoreFromSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_from_snapshot(x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreFromSnapshotErrorBody]`
- **Error**: `RestoreFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreFromSnapshotOrStr` | `amazon_directory_service/models/enums/x_amz_target_restore_from_snapshot.py` |
| `RestoreFromSnapshotErrorBody` | `amazon_directory_service/errors/restore_from_snapshot_error.py` |

### client.aws_directory_service.share_directory

- **Route**: `POST /#ShareDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def share_directory(x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ShareDirectoryErrorBody]`
- **Error**: `ShareDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetShareDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_share_directory.py` |
| `ShareDirectoryErrorBody` | `amazon_directory_service/errors/share_directory_error.py` |

### client.aws_directory_service.start_schema_extension

- **Route**: `POST /#StartSchemaExtension`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_schema_extension(x_amz_target: XAmzTargetStartSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSchemaExtensionErrorBody]`
- **Error**: `StartSchemaExtensionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSchemaExtensionOrStr` | `amazon_directory_service/models/enums/x_amz_target_start_schema_extension.py` |
| `StartSchemaExtensionErrorBody` | `amazon_directory_service/errors/start_schema_extension_error.py` |

### client.aws_directory_service.unshare_directory

- **Route**: `POST /#UnshareDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unshare_directory(x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnshareDirectoryErrorBody]`
- **Error**: `UnshareDirectoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnshareDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_unshare_directory.py` |
| `UnshareDirectoryErrorBody` | `amazon_directory_service/errors/unshare_directory_error.py` |

### client.aws_directory_service.update_conditional_forwarder

- **Route**: `POST /#UpdateConditionalForwarder`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_conditional_forwarder(x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateConditionalForwarderErrorBody]`
- **Error**: `UpdateConditionalForwarderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateConditionalForwarderOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_conditional_forwarder.py` |
| `UpdateConditionalForwarderErrorBody` | `amazon_directory_service/errors/update_conditional_forwarder_error.py` |

### client.aws_directory_service.update_directory_setup

- **Route**: `POST /#UpdateDirectorySetup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_directory_setup(x_amz_target: XAmzTargetUpdateDirectorySetupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDirectorySetupErrorBody]`
- **Error**: `UpdateDirectorySetupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDirectorySetupOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_directory_setup.py` |
| `UpdateDirectorySetupErrorBody` | `amazon_directory_service/errors/update_directory_setup_error.py` |

### client.aws_directory_service.update_number_of_domain_controllers

- **Route**: `POST /#UpdateNumberOfDomainControllers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_number_of_domain_controllers(x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNumberOfDomainControllersErrorBody]`
- **Error**: `UpdateNumberOfDomainControllersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNumberOfDomainControllersOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_number_of_domain_controllers.py` |
| `UpdateNumberOfDomainControllersErrorBody` | `amazon_directory_service/errors/update_number_of_domain_controllers_error.py` |

### client.aws_directory_service.update_radius

- **Route**: `POST /#UpdateRadius`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_radius(x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRadiusErrorBody]`
- **Error**: `UpdateRadiusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRadiusOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_radius.py` |
| `UpdateRadiusErrorBody` | `amazon_directory_service/errors/update_radius_error.py` |

### client.aws_directory_service.update_settings

- **Route**: `POST /#UpdateSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_settings(x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSettingsErrorBody]`
- **Error**: `UpdateSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSettingsOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_settings.py` |
| `UpdateSettingsErrorBody` | `amazon_directory_service/errors/update_settings_error.py` |

### client.aws_directory_service.update_trust

- **Route**: `POST /#UpdateTrust`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_trust(x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTrustErrorBody]`
- **Error**: `UpdateTrustErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTrustOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_trust.py` |
| `UpdateTrustErrorBody` | `amazon_directory_service/errors/update_trust_error.py` |

### client.aws_directory_service.verify_trust

- **Route**: `POST /#VerifyTrust`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def verify_trust(x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyTrustErrorBody]`
- **Error**: `VerifyTrustErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyTrustOrStr` | `amazon_directory_service/models/enums/x_amz_target_verify_trust.py` |
| `VerifyTrustErrorBody` | `amazon_directory_service/errors/verify_trust_error.py` |

