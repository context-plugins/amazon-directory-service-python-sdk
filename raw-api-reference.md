# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDirectoryServiceClient](amazon_directory_service/client.py)

## AdAssessment

> Source: [AdAssessment](amazon_directory_service/apis/ad_assessment.py)

<details>
<summary><code>def delete_ad_assessment(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAdAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a directory assessment and all associated data. This operation permanently removes the assessment results, validation reports, and configuration information. You cannot delete system-initiated assessments. You can delete customer-created assessments even if they are in progress.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ad_assessment.with_raw_response.delete_ad_assessment(
    XAmzTarget.DIRECTORY_SERVICE_20150416_DELETE_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAdAssessmentErrorBody
```

**Async**

```python
result = await async_client.ad_assessment.with_raw_response.delete_ad_assessment(
    XAmzTarget.DIRECTORY_SERVICE_20150416_DELETE_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAdAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_directory_service/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteAdAssessmentErrorBody](amazon_directory_service/errors/delete_ad_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAdAssessmentErrorBody](amazon_directory_service/errors/delete_ad_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ad_assessment(x_amz_target: XAmzTargetDescribeAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAdAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about a directory assessment, including its current status, validation results, and configuration details. Use this operation to monitor assessment progress and review results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ad_assessment.with_raw_response.describe_ad_assessment(
    XAmzTargetDescribeAdAssessment.DIRECTORY_SERVICE_20150416_DESCRIBE_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAdAssessmentErrorBody
```

**Async**

```python
result = await async_client.ad_assessment.with_raw_response.describe_ad_assessment(
    XAmzTargetDescribeAdAssessment.DIRECTORY_SERVICE_20150416_DESCRIBE_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAdAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAdAssessmentOrStr](amazon_directory_service/models/enums/x_amz_target_describe_ad_assessment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeAdAssessmentErrorBody](amazon_directory_service/errors/describe_ad_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAdAssessmentErrorBody](amazon_directory_service/errors/describe_ad_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ad_assessments(x_amz_target: XAmzTargetListAdAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAdAssessmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use this operation to monitor assessment status and manage multiple assessments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ad_assessment.with_raw_response.list_ad_assessments(
    XAmzTargetListAdAssessments.DIRECTORY_SERVICE_20150416_LIST_AD_ASSESSMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdAssessmentsErrorBody
```

**Async**

```python
result = await async_client.ad_assessment.with_raw_response.list_ad_assessments(
    XAmzTargetListAdAssessments.DIRECTORY_SERVICE_20150416_LIST_AD_ASSESSMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdAssessmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAdAssessmentsOrStr](amazon_directory_service/models/enums/x_amz_target_list_ad_assessments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListAdAssessmentsErrorBody](amazon_directory_service/errors/list_ad_assessments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAdAssessmentsErrorBody](amazon_directory_service/errors/list_ad_assessments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_ad_assessment(x_amz_target: XAmzTargetStartAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartAdAssessmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The assessment checks compatibility and connectivity of the self-managed AD environment. A directory assessment is automatically created when you create a hybrid directory. There are two types of assessments: CUSTOMER and SYSTEM. Your Amazon Web Services account has a limit of 100 CUSTOMER directory assessments. The assessment process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can monitor it with DescribeADAssessment. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with [i-10243420, i-10243410]. Note: You must provide exactly one DirectoryId or AssessmentConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ad_assessment.with_raw_response.start_ad_assessment(
    XAmzTargetStartAdAssessment.DIRECTORY_SERVICE_20150416_START_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAdAssessmentErrorBody
```

**Async**

```python
result = await async_client.ad_assessment.with_raw_response.start_ad_assessment(
    XAmzTargetStartAdAssessment.DIRECTORY_SERVICE_20150416_START_AD_ASSESSMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAdAssessmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartAdAssessmentOrStr](amazon_directory_service/models/enums/x_amz_target_start_ad_assessment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [StartAdAssessmentErrorBody](amazon_directory_service/errors/start_ad_assessment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartAdAssessmentErrorBody](amazon_directory_service/errors/start_ad_assessment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AwsDirectoryService

> Source: [AwsDirectoryService](amazon_directory_service/apis/aws_directory_service.py)

<details>
<summary><code>def accept_shared_directory(x_amz_target: XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptSharedDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a directory sharing request that was sent from the directory owner account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.accept_shared_directory(
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi.DIRECTORY_SERVICE_20150416_ACCEPT_SHARED_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptSharedDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.accept_shared_directory(
    XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApi.DIRECTORY_SERVICE_20150416_ACCEPT_SHARED_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptSharedDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDirectoryServiceAwsDirectoryServiceApiOrStr](amazon_directory_service/models/enums/x_amz_target_aws_directory_service_aws_directory_service_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [AcceptSharedDirectoryErrorBody](amazon_directory_service/errors/accept_shared_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptSharedDirectoryErrorBody](amazon_directory_service/errors/accept_shared_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_ip_routes(x_amz_target: XAmzTargetAddIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddIpRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from your Microsoft AD on Amazon Web Services to a peer VPC. Before you call AddIpRoutes, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the AddIpRoutes operation, see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.add_ip_routes(
    XAmzTargetAddIpRoutes.DIRECTORY_SERVICE_20150416_ADD_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddIpRoutesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.add_ip_routes(
    XAmzTargetAddIpRoutes.DIRECTORY_SERVICE_20150416_ADD_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddIpRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddIpRoutesOrStr](amazon_directory_service/models/enums/x_amz_target_add_ip_routes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [AddIpRoutesErrorBody](amazon_directory_service/errors/add_ip_routes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddIpRoutesErrorBody](amazon_directory_service/errors/add_ip_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_region(x_amz_target: XAmzTargetAddRegionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddRegionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds two domain controllers in the specified Region for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.add_region(
    XAmzTargetAddRegion.DIRECTORY_SERVICE_20150416_ADD_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddRegionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.add_region(
    XAmzTargetAddRegion.DIRECTORY_SERVICE_20150416_ADD_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddRegionOrStr](amazon_directory_service/models/enums/x_amz_target_add_region.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [AddRegionErrorBody](amazon_directory_service/errors/add_region_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddRegionErrorBody](amazon_directory_service/errors/add_region_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_tags_to_resource(x_amz_target: XAmzTargetAddTagsToResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50 tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.add_tags_to_resource(
    XAmzTargetAddTagsToResource.DIRECTORY_SERVICE_20150416_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.add_tags_to_resource(
    XAmzTargetAddTagsToResource.DIRECTORY_SERVICE_20150416_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddTagsToResourceOrStr](amazon_directory_service/models/enums/x_amz_target_add_tags_to_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_directory_service/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_directory_service/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_schema_extension(x_amz_target: XAmzTargetCancelSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelSchemaExtensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled during any of the following states; Initializing, CreatingSnapshot, and UpdatingSchema.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.cancel_schema_extension(
    XAmzTargetCancelSchemaExtension.DIRECTORY_SERVICE_20150416_CANCEL_SCHEMA_EXTENSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSchemaExtensionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.cancel_schema_extension(
    XAmzTargetCancelSchemaExtension.DIRECTORY_SERVICE_20150416_CANCEL_SCHEMA_EXTENSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSchemaExtensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCancelSchemaExtensionOrStr](amazon_directory_service/models/enums/x_amz_target_cancel_schema_extension.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CancelSchemaExtensionErrorBody](amazon_directory_service/errors/cancel_schema_extension_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelSchemaExtensionErrorBody](amazon_directory_service/errors/cancel_schema_extension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def connect_directory(x_amz_target: XAmzTargetConnectDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConnectDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an AD Connector to connect to a self-managed directory. Before you call ConnectDirectory, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the ConnectDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.connect_directory(
    XAmzTargetConnectDirectory.DIRECTORY_SERVICE_20150416_CONNECT_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConnectDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.connect_directory(
    XAmzTargetConnectDirectory.DIRECTORY_SERVICE_20150416_CONNECT_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConnectDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConnectDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_connect_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ConnectDirectoryErrorBody](amazon_directory_service/errors/connect_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConnectDirectoryErrorBody](amazon_directory_service/errors/connect_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_alias(x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the access URL for the directory, such as http://.awsapps.com. After an alias has been created, it cannot be deleted or reused, so this operation should only be used when absolutely necessary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_alias(
    XAmzTargetCreateAlias.DIRECTORY_SERVICE_20150416_CREATE_ALIAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_alias(
    XAmzTargetCreateAlias.DIRECTORY_SERVICE_20150416_CREATE_ALIAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAliasOrStr](amazon_directory_service/models/enums/x_amz_target_create_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateAliasErrorBody](amazon_directory_service/errors/create_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAliasErrorBody](amazon_directory_service/errors/create_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_computer(x_amz_target: XAmzTargetCreateComputerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateComputerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Active Directory computer object in the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_computer(
    XAmzTargetCreateComputer.DIRECTORY_SERVICE_20150416_CREATE_COMPUTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComputerErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_computer(
    XAmzTargetCreateComputer.DIRECTORY_SERVICE_20150416_CREATE_COMPUTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComputerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateComputerOrStr](amazon_directory_service/models/enums/x_amz_target_create_computer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateComputerErrorBody](amazon_directory_service/errors/create_computer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateComputerErrorBody](amazon_directory_service/errors/create_computer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_conditional_forwarder(x_amz_target: XAmzTargetCreateConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateConditionalForwarderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders are required in order to set up a trust relationship with another domain. The conditional forwarder points to the trusted domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_conditional_forwarder(
    XAmzTargetCreateConditionalForwarder.DIRECTORY_SERVICE_20150416_CREATE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConditionalForwarderErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_conditional_forwarder(
    XAmzTargetCreateConditionalForwarder.DIRECTORY_SERVICE_20150416_CREATE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConditionalForwarderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateConditionalForwarderOrStr](amazon_directory_service/models/enums/x_amz_target_create_conditional_forwarder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateConditionalForwarderErrorBody](amazon_directory_service/errors/create_conditional_forwarder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateConditionalForwarderErrorBody](amazon_directory_service/errors/create_conditional_forwarder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_directory(x_amz_target: XAmzTargetCreateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Simple AD directory. For more information, see Simple Active Directory in the Directory Service Admin Guide. Before you call CreateDirectory, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the CreateDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_directory(
    XAmzTargetCreateDirectory.DIRECTORY_SERVICE_20150416_CREATE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_directory(
    XAmzTargetCreateDirectory.DIRECTORY_SERVICE_20150416_CREATE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_create_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateDirectoryErrorBody](amazon_directory_service/errors/create_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDirectoryErrorBody](amazon_directory_service/errors/create_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_log_subscription(x_amz_target: XAmzTargetCreateLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLogSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscription to forward real-time Directory Service domain controller security logs to the specified Amazon CloudWatch log group in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_log_subscription(
    XAmzTargetCreateLogSubscription.DIRECTORY_SERVICE_20150416_CREATE_LOG_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogSubscriptionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_log_subscription(
    XAmzTargetCreateLogSubscription.DIRECTORY_SERVICE_20150416_CREATE_LOG_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLogSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLogSubscriptionOrStr](amazon_directory_service/models/enums/x_amz_target_create_log_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateLogSubscriptionErrorBody](amazon_directory_service/errors/create_log_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLogSubscriptionErrorBody](amazon_directory_service/errors/create_log_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_microsoft_ad(x_amz_target: XAmzTargetCreateMicrosoftAdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateMicrosoftAdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see Managed Microsoft AD in the Directory Service Admin Guide. Before you call CreateMicrosoftAD, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the CreateMicrosoftAD operation, see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_microsoft_ad(
    XAmzTargetCreateMicrosoftAd.DIRECTORY_SERVICE_20150416_CREATE_MICROSOFT_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMicrosoftAdErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_microsoft_ad(
    XAmzTargetCreateMicrosoftAd.DIRECTORY_SERVICE_20150416_CREATE_MICROSOFT_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMicrosoftAdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateMicrosoftAdOrStr](amazon_directory_service/models/enums/x_amz_target_create_microsoft_ad.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateMicrosoftAdErrorBody](amazon_directory_service/errors/create_microsoft_ad_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateMicrosoftAdErrorBody](amazon_directory_service/errors/create_microsoft_ad_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_snapshot(x_amz_target: XAmzTargetCreateSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud. You cannot take snapshots of AD Connector directories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_snapshot(
    XAmzTargetCreateSnapshot.DIRECTORY_SERVICE_20150416_CREATE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSnapshotErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_snapshot(
    XAmzTargetCreateSnapshot.DIRECTORY_SERVICE_20150416_CREATE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateSnapshotOrStr](amazon_directory_service/models/enums/x_amz_target_create_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateSnapshotErrorBody](amazon_directory_service/errors/create_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSnapshotErrorBody](amazon_directory_service/errors/create_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_trust(x_amz_target: XAmzTargetCreateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTrustErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example, you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft Active Directory. This would allow you to provide users and groups access to resources in either domain, with a single set of credentials. This action initiates the creation of the Amazon Web Services side of a trust relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest trust or an external trust.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.create_trust(
    XAmzTargetCreateTrust.DIRECTORY_SERVICE_20150416_CREATE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.create_trust(
    XAmzTargetCreateTrust.DIRECTORY_SERVICE_20150416_CREATE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTrustOrStr](amazon_directory_service/models/enums/x_amz_target_create_trust.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateTrustErrorBody](amazon_directory_service/errors/create_trust_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTrustErrorBody](amazon_directory_service/errors/create_trust_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_conditional_forwarder(x_amz_target: XAmzTargetDeleteConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConditionalForwarderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.delete_conditional_forwarder(
    XAmzTargetDeleteConditionalForwarder.DIRECTORY_SERVICE_20150416_DELETE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConditionalForwarderErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.delete_conditional_forwarder(
    XAmzTargetDeleteConditionalForwarder.DIRECTORY_SERVICE_20150416_DELETE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConditionalForwarderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConditionalForwarderOrStr](amazon_directory_service/models/enums/x_amz_target_delete_conditional_forwarder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteConditionalForwarderErrorBody](amazon_directory_service/errors/delete_conditional_forwarder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConditionalForwarderErrorBody](amazon_directory_service/errors/delete_conditional_forwarder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_directory(x_amz_target: XAmzTargetDeleteDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Directory Service directory. Before you call DeleteDirectory, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the DeleteDirectory operation, see Directory Service API Permissions: Actions, Resources, and Conditions Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.delete_directory(
    XAmzTargetDeleteDirectory.DIRECTORY_SERVICE_20150416_DELETE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.delete_directory(
    XAmzTargetDeleteDirectory.DIRECTORY_SERVICE_20150416_DELETE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_delete_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteDirectoryErrorBody](amazon_directory_service/errors/delete_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDirectoryErrorBody](amazon_directory_service/errors/delete_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_log_subscription(x_amz_target: XAmzTargetDeleteLogSubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLogSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified log subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.delete_log_subscription(
    XAmzTargetDeleteLogSubscription.DIRECTORY_SERVICE_20150416_DELETE_LOG_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogSubscriptionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.delete_log_subscription(
    XAmzTargetDeleteLogSubscription.DIRECTORY_SERVICE_20150416_DELETE_LOG_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLogSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLogSubscriptionOrStr](amazon_directory_service/models/enums/x_amz_target_delete_log_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteLogSubscriptionErrorBody](amazon_directory_service/errors/delete_log_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLogSubscriptionErrorBody](amazon_directory_service/errors/delete_log_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_snapshot(x_amz_target: XAmzTargetDeleteSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a directory snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.delete_snapshot(
    XAmzTargetDeleteSnapshot.DIRECTORY_SERVICE_20150416_DELETE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSnapshotErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.delete_snapshot(
    XAmzTargetDeleteSnapshot.DIRECTORY_SERVICE_20150416_DELETE_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSnapshotOrStr](amazon_directory_service/models/enums/x_amz_target_delete_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteSnapshotErrorBody](amazon_directory_service/errors/delete_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSnapshotErrorBody](amazon_directory_service/errors/delete_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trust(x_amz_target: XAmzTargetDeleteTrustOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTrustErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.delete_trust(
    XAmzTargetDeleteTrust.DIRECTORY_SERVICE_20150416_DELETE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.delete_trust(
    XAmzTargetDeleteTrust.DIRECTORY_SERVICE_20150416_DELETE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTrustOrStr](amazon_directory_service/models/enums/x_amz_target_delete_trust.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeleteTrustErrorBody](amazon_directory_service/errors/delete_trust_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTrustErrorBody](amazon_directory_service/errors/delete_trust_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_certificate(x_amz_target: XAmzTargetDeregisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes from the system the certificate that was registered for secure LDAP or client certificate authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.deregister_certificate(
    XAmzTargetDeregisterCertificate.DIRECTORY_SERVICE_20150416_DEREGISTER_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterCertificateErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.deregister_certificate(
    XAmzTargetDeregisterCertificate.DIRECTORY_SERVICE_20150416_DEREGISTER_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterCertificateOrStr](amazon_directory_service/models/enums/x_amz_target_deregister_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeregisterCertificateErrorBody](amazon_directory_service/errors/deregister_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterCertificateErrorBody](amazon_directory_service/errors/deregister_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_event_topic(x_amz_target: XAmzTargetDeregisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterEventTopicErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified directory as a publisher to the specified Amazon SNS topic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.deregister_event_topic(
    XAmzTargetDeregisterEventTopic.DIRECTORY_SERVICE_20150416_DEREGISTER_EVENT_TOPIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterEventTopicErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.deregister_event_topic(
    XAmzTargetDeregisterEventTopic.DIRECTORY_SERVICE_20150416_DEREGISTER_EVENT_TOPIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterEventTopicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterEventTopicOrStr](amazon_directory_service/models/enums/x_amz_target_deregister_event_topic.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DeregisterEventTopicErrorBody](amazon_directory_service/errors/deregister_event_topic_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterEventTopicErrorBody](amazon_directory_service/errors/deregister_event_topic_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_certificate(x_amz_target: XAmzTargetDescribeCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays information about the certificate registered for secure LDAP or client certificate authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_certificate(
    XAmzTargetDescribeCertificate.DIRECTORY_SERVICE_20150416_DESCRIBE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificateErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_certificate(
    XAmzTargetDescribeCertificate.DIRECTORY_SERVICE_20150416_DESCRIBE_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCertificateOrStr](amazon_directory_service/models/enums/x_amz_target_describe_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeCertificateErrorBody](amazon_directory_service/errors/describe_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCertificateErrorBody](amazon_directory_service/errors/describe_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_client_authentication_settings(x_amz_target: XAmzTargetDescribeClientAuthenticationSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeClientAuthenticationSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the type of client authentication for the specified directory, if the type is specified. If no type is specified, information about all client authentication types that are supported for the specified directory is retrieved. Currently, only SmartCard is supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_client_authentication_settings(
    XAmzTargetDescribeClientAuthenticationSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_CLIENT_AUTHENTICATION_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClientAuthenticationSettingsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_client_authentication_settings(
    XAmzTargetDescribeClientAuthenticationSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_CLIENT_AUTHENTICATION_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClientAuthenticationSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeClientAuthenticationSettingsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_client_authentication_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeClientAuthenticationSettingsErrorBody](amazon_directory_service/errors/describe_client_authentication_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeClientAuthenticationSettingsErrorBody](amazon_directory_service/errors/describe_client_authentication_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_conditional_forwarders(x_amz_target: XAmzTargetDescribeConditionalForwardersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConditionalForwardersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains information about the conditional forwarders for this account. If no input parameters are provided for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_conditional_forwarders(
    XAmzTargetDescribeConditionalForwarders.DIRECTORY_SERVICE_20150416_DESCRIBE_CONDITIONAL_FORWARDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConditionalForwardersErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_conditional_forwarders(
    XAmzTargetDescribeConditionalForwarders.DIRECTORY_SERVICE_20150416_DESCRIBE_CONDITIONAL_FORWARDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConditionalForwardersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConditionalForwardersOrStr](amazon_directory_service/models/enums/x_amz_target_describe_conditional_forwarders.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeConditionalForwardersErrorBody](amazon_directory_service/errors/describe_conditional_forwarders_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConditionalForwardersErrorBody](amazon_directory_service/errors/describe_conditional_forwarders_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_directories(x_amz_target: XAmzTargetDescribeDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains information about the directories that belong to this account. You can retrieve information about specific directories by passing the directory identifiers in the DirectoryIds parameter. Otherwise, all directories that belong to the current account are returned. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the DescribeDirectoriesResult.NextToken member contains a token that you pass in the next call to DescribeDirectories to retrieve the next set of items. You can also specify a maximum number of return results with the Limit parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_directories(
    XAmzTargetDescribeDirectories.DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectoriesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_directories(
    XAmzTargetDescribeDirectories.DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDirectoriesOrStr](amazon_directory_service/models/enums/x_amz_target_describe_directories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeDirectoriesErrorBody](amazon_directory_service/errors/describe_directories_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectoriesErrorBody](amazon_directory_service/errors/describe_directories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_controllers(x_amz_target: XAmzTargetDescribeDomainControllersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDomainControllersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information about any domain controllers in your directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_domain_controllers(
    XAmzTargetDescribeDomainControllers.DIRECTORY_SERVICE_20150416_DESCRIBE_DOMAIN_CONTROLLERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainControllersErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_domain_controllers(
    XAmzTargetDescribeDomainControllers.DIRECTORY_SERVICE_20150416_DESCRIBE_DOMAIN_CONTROLLERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainControllersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDomainControllersOrStr](amazon_directory_service/models/enums/x_amz_target_describe_domain_controllers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeDomainControllersErrorBody](amazon_directory_service/errors/describe_domain_controllers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDomainControllersErrorBody](amazon_directory_service/errors/describe_domain_controllers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_topics(x_amz_target: XAmzTargetDescribeEventTopicsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventTopicsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains information about which Amazon SNS topics receive status messages from the specified directory. If no input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_event_topics(
    XAmzTargetDescribeEventTopics.DIRECTORY_SERVICE_20150416_DESCRIBE_EVENT_TOPICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventTopicsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_event_topics(
    XAmzTargetDescribeEventTopics.DIRECTORY_SERVICE_20150416_DESCRIBE_EVENT_TOPICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventTopicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventTopicsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_event_topics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeEventTopicsErrorBody](amazon_directory_service/errors/describe_event_topics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventTopicsErrorBody](amazon_directory_service/errors/describe_event_topics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ldaps_settings(x_amz_target: XAmzTargetDescribeLdapsSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLdapsSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the status of LDAP security for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_ldaps_settings(
    XAmzTargetDescribeLdapsSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_LDAPS_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLdapsSettingsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_ldaps_settings(
    XAmzTargetDescribeLdapsSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_LDAPS_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLdapsSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLdapsSettingsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_ldaps_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeLdapsSettingsErrorBody](amazon_directory_service/errors/describe_ldaps_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLdapsSettingsErrorBody](amazon_directory_service/errors/describe_ldaps_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_regions(x_amz_target: XAmzTargetDescribeRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRegionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information about the Regions that are configured for multi-Region replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_regions(
    XAmzTargetDescribeRegions.DIRECTORY_SERVICE_20150416_DESCRIBE_REGIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegionsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_regions(
    XAmzTargetDescribeRegions.DIRECTORY_SERVICE_20150416_DESCRIBE_REGIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRegionsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_regions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeRegionsErrorBody](amazon_directory_service/errors/describe_regions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRegionsErrorBody](amazon_directory_service/errors/describe_regions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_settings(x_amz_target: XAmzTargetDescribeSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the configurable settings for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_settings(
    XAmzTargetDescribeSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSettingsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_settings(
    XAmzTargetDescribeSettings.DIRECTORY_SERVICE_20150416_DESCRIBE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSettingsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeSettingsErrorBody](amazon_directory_service/errors/describe_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSettingsErrorBody](amazon_directory_service/errors/describe_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_shared_directories(x_amz_target: XAmzTargetDescribeSharedDirectoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSharedDirectoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the shared directories in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_shared_directories(
    XAmzTargetDescribeSharedDirectories.DIRECTORY_SERVICE_20150416_DESCRIBE_SHARED_DIRECTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSharedDirectoriesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_shared_directories(
    XAmzTargetDescribeSharedDirectories.DIRECTORY_SERVICE_20150416_DESCRIBE_SHARED_DIRECTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSharedDirectoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSharedDirectoriesOrStr](amazon_directory_service/models/enums/x_amz_target_describe_shared_directories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeSharedDirectoriesErrorBody](amazon_directory_service/errors/describe_shared_directories_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSharedDirectoriesErrorBody](amazon_directory_service/errors/describe_shared_directories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_snapshots(x_amz_target: XAmzTargetDescribeSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains information about the directory snapshots that belong to this account. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to retrieve the next set of items. You can also specify a maximum number of return results with the Limit parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_snapshots(
    XAmzTargetDescribeSnapshots.DIRECTORY_SERVICE_20150416_DESCRIBE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSnapshotsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_snapshots(
    XAmzTargetDescribeSnapshots.DIRECTORY_SERVICE_20150416_DESCRIBE_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSnapshotsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeSnapshotsErrorBody](amazon_directory_service/errors/describe_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSnapshotsErrorBody](amazon_directory_service/errors/describe_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trusts(x_amz_target: XAmzTargetDescribeTrustsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrustsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains information about the trust relationships for this account. If no input parameters are provided, such as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_trusts(
    XAmzTargetDescribeTrusts.DIRECTORY_SERVICE_20150416_DESCRIBE_TRUSTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_trusts(
    XAmzTargetDescribeTrusts.DIRECTORY_SERVICE_20150416_DESCRIBE_TRUSTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTrustsOrStr](amazon_directory_service/models/enums/x_amz_target_describe_trusts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeTrustsErrorBody](amazon_directory_service/errors/describe_trusts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrustsErrorBody](amazon_directory_service/errors/describe_trusts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_update_directory(x_amz_target: XAmzTargetDescribeUpdateDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUpdateDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the updates of a directory for a particular update type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.describe_update_directory(
    XAmzTargetDescribeUpdateDirectory.DIRECTORY_SERVICE_20150416_DESCRIBE_UPDATE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUpdateDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.describe_update_directory(
    XAmzTargetDescribeUpdateDirectory.DIRECTORY_SERVICE_20150416_DESCRIBE_UPDATE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUpdateDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUpdateDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_describe_update_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeUpdateDirectoryErrorBody](amazon_directory_service/errors/describe_update_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUpdateDirectoryErrorBody](amazon_directory_service/errors/describe_update_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_client_authentication(x_amz_target: XAmzTargetDisableClientAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableClientAuthenticationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables alternative client authentication methods for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.disable_client_authentication(
    XAmzTargetDisableClientAuthentication.DIRECTORY_SERVICE_20150416_DISABLE_CLIENT_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableClientAuthenticationErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.disable_client_authentication(
    XAmzTargetDisableClientAuthentication.DIRECTORY_SERVICE_20150416_DISABLE_CLIENT_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableClientAuthenticationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableClientAuthenticationOrStr](amazon_directory_service/models/enums/x_amz_target_disable_client_authentication.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableClientAuthenticationErrorBody](amazon_directory_service/errors/disable_client_authentication_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableClientAuthenticationErrorBody](amazon_directory_service/errors/disable_client_authentication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_ldaps(x_amz_target: XAmzTargetDisableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableLdapsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates LDAP secure calls for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.disable_ldaps(
    XAmzTargetDisableLdaps.DIRECTORY_SERVICE_20150416_DISABLE_LDAPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableLdapsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.disable_ldaps(
    XAmzTargetDisableLdaps.DIRECTORY_SERVICE_20150416_DISABLE_LDAPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableLdapsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableLdapsOrStr](amazon_directory_service/models/enums/x_amz_target_disable_ldaps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableLdapsErrorBody](amazon_directory_service/errors/disable_ldaps_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableLdapsErrorBody](amazon_directory_service/errors/disable_ldaps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_radius(x_amz_target: XAmzTargetDisableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableRadiusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector or Microsoft AD directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.disable_radius(
    XAmzTargetDisableRadius.DIRECTORY_SERVICE_20150416_DISABLE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableRadiusErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.disable_radius(
    XAmzTargetDisableRadius.DIRECTORY_SERVICE_20150416_DISABLE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableRadiusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableRadiusOrStr](amazon_directory_service/models/enums/x_amz_target_disable_radius.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableRadiusErrorBody](amazon_directory_service/errors/disable_radius_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableRadiusErrorBody](amazon_directory_service/errors/disable_radius_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_sso(x_amz_target: XAmzTargetDisableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableSsoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables single-sign on for a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.disable_sso(
    XAmzTargetDisableSso.DIRECTORY_SERVICE_20150416_DISABLE_SSO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableSsoErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.disable_sso(
    XAmzTargetDisableSso.DIRECTORY_SERVICE_20150416_DISABLE_SSO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableSsoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableSsoOrStr](amazon_directory_service/models/enums/x_amz_target_disable_sso.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableSsoErrorBody](amazon_directory_service/errors/disable_sso_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableSsoErrorBody](amazon_directory_service/errors/disable_sso_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_client_authentication(x_amz_target: XAmzTargetEnableClientAuthenticationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableClientAuthenticationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables alternative client authentication methods for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.enable_client_authentication(
    XAmzTargetEnableClientAuthentication.DIRECTORY_SERVICE_20150416_ENABLE_CLIENT_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableClientAuthenticationErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.enable_client_authentication(
    XAmzTargetEnableClientAuthentication.DIRECTORY_SERVICE_20150416_ENABLE_CLIENT_AUTHENTICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableClientAuthenticationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableClientAuthenticationOrStr](amazon_directory_service/models/enums/x_amz_target_enable_client_authentication.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableClientAuthenticationErrorBody](amazon_directory_service/errors/enable_client_authentication_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableClientAuthenticationErrorBody](amazon_directory_service/errors/enable_client_authentication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_ldaps(x_amz_target: XAmzTargetEnableLdapsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableLdapsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates the switch for the specific directory to always use LDAP secure calls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.enable_ldaps(
    XAmzTargetEnableLdaps.DIRECTORY_SERVICE_20150416_ENABLE_LDAPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableLdapsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.enable_ldaps(
    XAmzTargetEnableLdaps.DIRECTORY_SERVICE_20150416_ENABLE_LDAPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableLdapsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableLdapsOrStr](amazon_directory_service/models/enums/x_amz_target_enable_ldaps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableLdapsErrorBody](amazon_directory_service/errors/enable_ldaps_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableLdapsErrorBody](amazon_directory_service/errors/enable_ldaps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_radius(x_amz_target: XAmzTargetEnableRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableRadiusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector or Microsoft AD directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.enable_radius(
    XAmzTargetEnableRadius.DIRECTORY_SERVICE_20150416_ENABLE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableRadiusErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.enable_radius(
    XAmzTargetEnableRadius.DIRECTORY_SERVICE_20150416_ENABLE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableRadiusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableRadiusOrStr](amazon_directory_service/models/enums/x_amz_target_enable_radius.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableRadiusErrorBody](amazon_directory_service/errors/enable_radius_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableRadiusErrorBody](amazon_directory_service/errors/enable_radius_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_sso(x_amz_target: XAmzTargetEnableSsoOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableSsoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain Amazon Web Services services from a computer joined to the directory without having to enter their credentials separately.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.enable_sso(
    XAmzTargetEnableSso.DIRECTORY_SERVICE_20150416_ENABLE_SSO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableSsoErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.enable_sso(
    XAmzTargetEnableSso.DIRECTORY_SERVICE_20150416_ENABLE_SSO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableSsoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableSsoOrStr](amazon_directory_service/models/enums/x_amz_target_enable_sso.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableSsoErrorBody](amazon_directory_service/errors/enable_sso_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableSsoErrorBody](amazon_directory_service/errors/enable_sso_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_directory_limits(x_amz_target: XAmzTargetGetDirectoryLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDirectoryLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains directory limit information for the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.get_directory_limits(
    XAmzTargetGetDirectoryLimits.DIRECTORY_SERVICE_20150416_GET_DIRECTORY_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectoryLimitsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.get_directory_limits(
    XAmzTargetGetDirectoryLimits.DIRECTORY_SERVICE_20150416_GET_DIRECTORY_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDirectoryLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDirectoryLimitsOrStr](amazon_directory_service/models/enums/x_amz_target_get_directory_limits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [GetDirectoryLimitsErrorBody](amazon_directory_service/errors/get_directory_limits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDirectoryLimitsErrorBody](amazon_directory_service/errors/get_directory_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_snapshot_limits(x_amz_target: XAmzTargetGetSnapshotLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSnapshotLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains the manual snapshot limits for a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.get_snapshot_limits(
    XAmzTargetGetSnapshotLimits.DIRECTORY_SERVICE_20150416_GET_SNAPSHOT_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSnapshotLimitsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.get_snapshot_limits(
    XAmzTargetGetSnapshotLimits.DIRECTORY_SERVICE_20150416_GET_SNAPSHOT_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSnapshotLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSnapshotLimitsOrStr](amazon_directory_service/models/enums/x_amz_target_get_snapshot_limits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [GetSnapshotLimitsErrorBody](amazon_directory_service/errors/get_snapshot_limits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSnapshotLimitsErrorBody](amazon_directory_service/errors/get_snapshot_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_certificates(x_amz_target: XAmzTargetListCertificatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For the specified directory, lists all the certificates registered for a secure LDAP or client certificate authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.list_certificates(
    XAmzTargetListCertificates.DIRECTORY_SERVICE_20150416_LIST_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.list_certificates(
    XAmzTargetListCertificates.DIRECTORY_SERVICE_20150416_LIST_CERTIFICATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCertificatesOrStr](amazon_directory_service/models/enums/x_amz_target_list_certificates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListCertificatesErrorBody](amazon_directory_service/errors/list_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCertificatesErrorBody](amazon_directory_service/errors/list_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ip_routes(x_amz_target: XAmzTargetListIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIpRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the address blocks that you have added to a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.list_ip_routes(
    XAmzTargetListIpRoutes.DIRECTORY_SERVICE_20150416_LIST_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpRoutesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.list_ip_routes(
    XAmzTargetListIpRoutes.DIRECTORY_SERVICE_20150416_LIST_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIpRoutesOrStr](amazon_directory_service/models/enums/x_amz_target_list_ip_routes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListIpRoutesErrorBody](amazon_directory_service/errors/list_ip_routes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIpRoutesErrorBody](amazon_directory_service/errors/list_ip_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_log_subscriptions(x_amz_target: XAmzTargetListLogSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLogSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the active log subscriptions for the Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.list_log_subscriptions(
    XAmzTargetListLogSubscriptions.DIRECTORY_SERVICE_20150416_LIST_LOG_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.list_log_subscriptions(
    XAmzTargetListLogSubscriptions.DIRECTORY_SERVICE_20150416_LIST_LOG_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLogSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLogSubscriptionsOrStr](amazon_directory_service/models/enums/x_amz_target_list_log_subscriptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListLogSubscriptionsErrorBody](amazon_directory_service/errors/list_log_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLogSubscriptionsErrorBody](amazon_directory_service/errors/list_log_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schema_extensions(x_amz_target: XAmzTargetListSchemaExtensionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSchemaExtensionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all schema extensions applied to a Microsoft AD Directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.list_schema_extensions(
    XAmzTargetListSchemaExtensions.DIRECTORY_SERVICE_20150416_LIST_SCHEMA_EXTENSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSchemaExtensionsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.list_schema_extensions(
    XAmzTargetListSchemaExtensions.DIRECTORY_SERVICE_20150416_LIST_SCHEMA_EXTENSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSchemaExtensionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSchemaExtensionsOrStr](amazon_directory_service/models/enums/x_amz_target_list_schema_extensions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListSchemaExtensionsErrorBody](amazon_directory_service/errors/list_schema_extensions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSchemaExtensionsErrorBody](amazon_directory_service/errors/list_schema_extensions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags on a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.DIRECTORY_SERVICE_20150416_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.DIRECTORY_SERVICE_20150416_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_directory_service/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_directory_service/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_directory_service/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_certificate(x_amz_target: XAmzTargetRegisterCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a certificate for a secure LDAP or client certificate authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.register_certificate(
    XAmzTargetRegisterCertificate.DIRECTORY_SERVICE_20150416_REGISTER_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.register_certificate(
    XAmzTargetRegisterCertificate.DIRECTORY_SERVICE_20150416_REGISTER_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterCertificateOrStr](amazon_directory_service/models/enums/x_amz_target_register_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RegisterCertificateErrorBody](amazon_directory_service/errors/register_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterCertificateErrorBody](amazon_directory_service/errors/register_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_event_topic(x_amz_target: XAmzTargetRegisterEventTopicOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterEventTopicErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You also receive a notification when the directory returns to an Active status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.register_event_topic(
    XAmzTargetRegisterEventTopic.DIRECTORY_SERVICE_20150416_REGISTER_EVENT_TOPIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterEventTopicErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.register_event_topic(
    XAmzTargetRegisterEventTopic.DIRECTORY_SERVICE_20150416_REGISTER_EVENT_TOPIC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterEventTopicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterEventTopicOrStr](amazon_directory_service/models/enums/x_amz_target_register_event_topic.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RegisterEventTopicErrorBody](amazon_directory_service/errors/register_event_topic_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterEventTopicErrorBody](amazon_directory_service/errors/register_event_topic_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_shared_directory(x_amz_target: XAmzTargetRejectSharedDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RejectSharedDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a directory sharing request that was sent from the directory owner account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.reject_shared_directory(
    XAmzTargetRejectSharedDirectory.DIRECTORY_SERVICE_20150416_REJECT_SHARED_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectSharedDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.reject_shared_directory(
    XAmzTargetRejectSharedDirectory.DIRECTORY_SERVICE_20150416_REJECT_SHARED_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectSharedDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRejectSharedDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_reject_shared_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RejectSharedDirectoryErrorBody](amazon_directory_service/errors/reject_shared_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RejectSharedDirectoryErrorBody](amazon_directory_service/errors/reject_shared_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_ip_routes(x_amz_target: XAmzTargetRemoveIpRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveIpRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes IP address blocks from a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.remove_ip_routes(
    XAmzTargetRemoveIpRoutes.DIRECTORY_SERVICE_20150416_REMOVE_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveIpRoutesErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.remove_ip_routes(
    XAmzTargetRemoveIpRoutes.DIRECTORY_SERVICE_20150416_REMOVE_IP_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveIpRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveIpRoutesOrStr](amazon_directory_service/models/enums/x_amz_target_remove_ip_routes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RemoveIpRoutesErrorBody](amazon_directory_service/errors/remove_ip_routes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveIpRoutesErrorBody](amazon_directory_service/errors/remove_ip_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_region(x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveRegionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops all replication and removes the domain controllers from the specified Region. You cannot remove the primary Region with this operation. Instead, use the DeleteDirectory API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.remove_region(
    XAmzTargetRemoveRegion.DIRECTORY_SERVICE_20150416_REMOVE_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveRegionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.remove_region(
    XAmzTargetRemoveRegion.DIRECTORY_SERVICE_20150416_REMOVE_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveRegionOrStr](amazon_directory_service/models/enums/x_amz_target_remove_region.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RemoveRegionErrorBody](amazon_directory_service/errors/remove_region_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveRegionErrorBody](amazon_directory_service/errors/remove_region_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.DIRECTORY_SERVICE_20150416_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.DIRECTORY_SERVICE_20150416_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsFromResourceOrStr](amazon_directory_service/models/enums/x_amz_target_remove_tags_from_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_directory_service/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_directory_service/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_user_password(x_amz_target: XAmzTargetResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetUserPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will become enabled and can be authenticated following the API call. You can reset the password for any user in your directory with the following exceptions: For Simple AD, you cannot reset the password for any user that is a member of either the Domain Admins or Enterprise Admins group except for the administrator user. For Managed Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see What Gets Created in the Directory Service Administration Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.reset_user_password(
    XAmzTargetResetUserPassword.DIRECTORY_SERVICE_20150416_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetUserPasswordErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.reset_user_password(
    XAmzTargetResetUserPassword.DIRECTORY_SERVICE_20150416_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetUserPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResetUserPasswordOrStr](amazon_directory_service/models/enums/x_amz_target_reset_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ResetUserPasswordErrorBody](amazon_directory_service/errors/reset_user_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetUserPasswordErrorBody](amazon_directory_service/errors/reset_user_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_from_snapshot(x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any changes made to the directory after the snapshot date are overwritten. This action returns as soon as the restore operation is initiated. You can monitor the progress of the restore operation by calling the DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes to Active, the restore operation is complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.restore_from_snapshot(
    XAmzTargetRestoreFromSnapshot.DIRECTORY_SERVICE_20150416_RESTORE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.restore_from_snapshot(
    XAmzTargetRestoreFromSnapshot.DIRECTORY_SERVICE_20150416_RESTORE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreFromSnapshotOrStr](amazon_directory_service/models/enums/x_amz_target_restore_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RestoreFromSnapshotErrorBody](amazon_directory_service/errors/restore_from_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreFromSnapshotErrorBody](amazon_directory_service/errors/restore_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def share_directory(x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ShareDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This shared directory contains the metadata to provide access to the directory within the directory owner account. The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter determines whether the specified directory can be shared between Amazon Web Services accounts inside the same Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory consumer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.share_directory(
    XAmzTargetShareDirectory.DIRECTORY_SERVICE_20150416_SHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.share_directory(
    XAmzTargetShareDirectory.DIRECTORY_SERVICE_20150416_SHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetShareDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_share_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ShareDirectoryErrorBody](amazon_directory_service/errors/share_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ShareDirectoryErrorBody](amazon_directory_service/errors/share_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_schema_extension(x_amz_target: XAmzTargetStartSchemaExtensionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartSchemaExtensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a schema extension to a Microsoft AD directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.start_schema_extension(
    XAmzTargetStartSchemaExtension.DIRECTORY_SERVICE_20150416_START_SCHEMA_EXTENSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSchemaExtensionErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.start_schema_extension(
    XAmzTargetStartSchemaExtension.DIRECTORY_SERVICE_20150416_START_SCHEMA_EXTENSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSchemaExtensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartSchemaExtensionOrStr](amazon_directory_service/models/enums/x_amz_target_start_schema_extension.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [StartSchemaExtensionErrorBody](amazon_directory_service/errors/start_schema_extension_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartSchemaExtensionErrorBody](amazon_directory_service/errors/start_schema_extension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unshare_directory(x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnshareDirectoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the directory sharing between the directory owner and consumer accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.unshare_directory(
    XAmzTargetUnshareDirectory.DIRECTORY_SERVICE_20150416_UNSHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDirectoryErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.unshare_directory(
    XAmzTargetUnshareDirectory.DIRECTORY_SERVICE_20150416_UNSHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDirectoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnshareDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_unshare_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UnshareDirectoryErrorBody](amazon_directory_service/errors/unshare_directory_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnshareDirectoryErrorBody](amazon_directory_service/errors/unshare_directory_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_conditional_forwarder(x_amz_target: XAmzTargetUpdateConditionalForwarderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateConditionalForwarderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a conditional forwarder that has been set up for your Amazon Web Services directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_conditional_forwarder(
    XAmzTargetUpdateConditionalForwarder.DIRECTORY_SERVICE_20150416_UPDATE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConditionalForwarderErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_conditional_forwarder(
    XAmzTargetUpdateConditionalForwarder.DIRECTORY_SERVICE_20150416_UPDATE_CONDITIONAL_FORWARDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConditionalForwarderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateConditionalForwarderOrStr](amazon_directory_service/models/enums/x_amz_target_update_conditional_forwarder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateConditionalForwarderErrorBody](amazon_directory_service/errors/update_conditional_forwarder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateConditionalForwarderErrorBody](amazon_directory_service/errors/update_conditional_forwarder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_directory_setup(x_amz_target: XAmzTargetUpdateDirectorySetupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDirectorySetupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates directory configuration for the specified update type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_directory_setup(
    XAmzTargetUpdateDirectorySetup.DIRECTORY_SERVICE_20150416_UPDATE_DIRECTORY_SETUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectorySetupErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_directory_setup(
    XAmzTargetUpdateDirectorySetup.DIRECTORY_SERVICE_20150416_UPDATE_DIRECTORY_SETUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDirectorySetupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDirectorySetupOrStr](amazon_directory_service/models/enums/x_amz_target_update_directory_setup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateDirectorySetupErrorBody](amazon_directory_service/errors/update_directory_setup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDirectorySetupErrorBody](amazon_directory_service/errors/update_directory_setup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_number_of_domain_controllers(x_amz_target: XAmzTargetUpdateNumberOfDomainControllersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNumberOfDomainControllersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or removes domain controllers to or from the directory. Based on the difference between current value and new value (provided through this API call), domain controllers will be added or removed. It may take up to 45 minutes for any new domain controllers to become fully active once the requested number of domain controllers is updated. During this time, you cannot make another update request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_number_of_domain_controllers(
    XAmzTargetUpdateNumberOfDomainControllers.DIRECTORY_SERVICE_20150416_UPDATE_NUMBER_OF_DOMAIN_CONTROLLERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNumberOfDomainControllersErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_number_of_domain_controllers(
    XAmzTargetUpdateNumberOfDomainControllers.DIRECTORY_SERVICE_20150416_UPDATE_NUMBER_OF_DOMAIN_CONTROLLERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNumberOfDomainControllersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNumberOfDomainControllersOrStr](amazon_directory_service/models/enums/x_amz_target_update_number_of_domain_controllers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateNumberOfDomainControllersErrorBody](amazon_directory_service/errors/update_number_of_domain_controllers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNumberOfDomainControllersErrorBody](amazon_directory_service/errors/update_number_of_domain_controllers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_radius(x_amz_target: XAmzTargetUpdateRadiusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRadiusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or Microsoft AD directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_radius(
    XAmzTargetUpdateRadius.DIRECTORY_SERVICE_20150416_UPDATE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRadiusErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_radius(
    XAmzTargetUpdateRadius.DIRECTORY_SERVICE_20150416_UPDATE_RADIUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRadiusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRadiusOrStr](amazon_directory_service/models/enums/x_amz_target_update_radius.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateRadiusErrorBody](amazon_directory_service/errors/update_radius_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRadiusErrorBody](amazon_directory_service/errors/update_radius_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_settings(x_amz_target: XAmzTargetUpdateSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configurable settings for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_settings(
    XAmzTargetUpdateSettings.DIRECTORY_SERVICE_20150416_UPDATE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSettingsErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_settings(
    XAmzTargetUpdateSettings.DIRECTORY_SERVICE_20150416_UPDATE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSettingsOrStr](amazon_directory_service/models/enums/x_amz_target_update_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateSettingsErrorBody](amazon_directory_service/errors/update_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSettingsErrorBody](amazon_directory_service/errors/update_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_trust(x_amz_target: XAmzTargetUpdateTrustOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTrustErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active Directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.update_trust(
    XAmzTargetUpdateTrust.DIRECTORY_SERVICE_20150416_UPDATE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.update_trust(
    XAmzTargetUpdateTrust.DIRECTORY_SERVICE_20150416_UPDATE_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTrustOrStr](amazon_directory_service/models/enums/x_amz_target_update_trust.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateTrustErrorBody](amazon_directory_service/errors/update_trust_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTrustErrorBody](amazon_directory_service/errors/update_trust_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_trust(x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyTrustErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_directory_service.with_raw_response.verify_trust(
    XAmzTargetVerifyTrust.DIRECTORY_SERVICE_20150416_VERIFY_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyTrustErrorBody
```

**Async**

```python
result = await async_client.aws_directory_service.with_raw_response.verify_trust(
    XAmzTargetVerifyTrust.DIRECTORY_SERVICE_20150416_VERIFY_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyTrustErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyTrustOrStr](amazon_directory_service/models/enums/x_amz_target_verify_trust.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [VerifyTrustErrorBody](amazon_directory_service/errors/verify_trust_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyTrustErrorBody](amazon_directory_service/errors/verify_trust_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CaEnrollmentPolicy

> Source: [CaEnrollmentPolicy](amazon_directory_service/apis/ca_enrollment_policy.py)

<details>
<summary><code>def describe_ca_enrollment_policy(x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCaEnrollmentPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified directory. This policy determines how client certificates are automatically enrolled and managed through Amazon Web Services Private Certificate Authority.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ca_enrollment_policy.with_raw_response.describe_ca_enrollment_policy(
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi.DIRECTORY_SERVICE_20150416_DESCRIBE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCaEnrollmentPolicyErrorBody
```

**Async**

```python
result = await async_client.ca_enrollment_policy.with_raw_response.describe_ca_enrollment_policy(
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi.DIRECTORY_SERVICE_20150416_DESCRIBE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCaEnrollmentPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr](amazon_directory_service/models/enums/x_amz_target_aws_directory_service_ca_enrollment_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/describe_ca_enrollment_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/describe_ca_enrollment_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_ca_enrollment_policy(x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableCaEnrollmentPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic certificate enrollment and management for domain-joined clients, but does not affect existing certificates. Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing certificates remain valid and functional until they expire.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ca_enrollment_policy.with_raw_response.disable_ca_enrollment_policy(
    XAmzTargetDisableCaEnrollmentPolicy.DIRECTORY_SERVICE_20150416_DISABLE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableCaEnrollmentPolicyErrorBody
```

**Async**

```python
result = await async_client.ca_enrollment_policy.with_raw_response.disable_ca_enrollment_policy(
    XAmzTargetDisableCaEnrollmentPolicy.DIRECTORY_SERVICE_20150416_DISABLE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableCaEnrollmentPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableCaEnrollmentPolicyOrStr](amazon_directory_service/models/enums/x_amz_target_disable_ca_enrollment_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/disable_ca_enrollment_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/disable_ca_enrollment_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_ca_enrollment_policy(x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableCaEnrollmentPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined clients to automatically request and receive certificates from the specified Amazon Web Services Private Certificate Authority. Before enabling CA enrollment, ensure that the PCA connector is properly configured and accessible from the directory. The connector must be in an active state and have the necessary permissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ca_enrollment_policy.with_raw_response.enable_ca_enrollment_policy(
    XAmzTargetEnableCaEnrollmentPolicy.DIRECTORY_SERVICE_20150416_ENABLE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableCaEnrollmentPolicyErrorBody
```

**Async**

```python
result = await async_client.ca_enrollment_policy.with_raw_response.enable_ca_enrollment_policy(
    XAmzTargetEnableCaEnrollmentPolicy.DIRECTORY_SERVICE_20150416_ENABLE_CA_ENROLLMENT_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableCaEnrollmentPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableCaEnrollmentPolicyOrStr](amazon_directory_service/models/enums/x_amz_target_enable_ca_enrollment_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/enable_ca_enrollment_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableCaEnrollmentPolicyErrorBody](amazon_directory_service/errors/enable_ca_enrollment_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DirectoryDataAccess

> Source: [DirectoryDataAccess](amazon_directory_service/apis/directory_data_access.py)

<details>
<summary><code>def describe_directory_data_access(x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDirectoryDataAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains status of directory data access enablement through the Directory Service Data API for the specified directory.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.directory_data_access.with_raw_response.describe_directory_data_access(
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi.DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectoryDataAccessErrorBody
```

**Async**

```python
result = await async_client.directory_data_access.with_raw_response.describe_directory_data_access(
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi.DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDirectoryDataAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr](amazon_directory_service/models/enums/x_amz_target_aws_directory_service_directory_data_access_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeDirectoryDataAccessErrorBody](amazon_directory_service/errors/describe_directory_data_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDirectoryDataAccessErrorBody](amazon_directory_service/errors/describe_directory_data_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_directory_data_access(x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableDirectoryDataAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates access to directory data via the Directory Service Data API for the specified directory. For more information, see Directory Service Data API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.directory_data_access.with_raw_response.disable_directory_data_access(
    XAmzTargetDisableDirectoryDataAccess.DIRECTORY_SERVICE_20150416_DISABLE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableDirectoryDataAccessErrorBody
```

**Async**

```python
result = await async_client.directory_data_access.with_raw_response.disable_directory_data_access(
    XAmzTargetDisableDirectoryDataAccess.DIRECTORY_SERVICE_20150416_DISABLE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableDirectoryDataAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableDirectoryDataAccessOrStr](amazon_directory_service/models/enums/x_amz_target_disable_directory_data_access.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DisableDirectoryDataAccessErrorBody](amazon_directory_service/errors/disable_directory_data_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableDirectoryDataAccessErrorBody](amazon_directory_service/errors/disable_directory_data_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_directory_data_access(x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableDirectoryDataAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables access to directory data via the Directory Service Data API for the specified directory. For more information, see Directory Service Data API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.directory_data_access.with_raw_response.enable_directory_data_access(
    XAmzTargetEnableDirectoryDataAccess.DIRECTORY_SERVICE_20150416_ENABLE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableDirectoryDataAccessErrorBody
```

**Async**

```python
result = await async_client.directory_data_access.with_raw_response.enable_directory_data_access(
    XAmzTargetEnableDirectoryDataAccess.DIRECTORY_SERVICE_20150416_ENABLE_DIRECTORY_DATA_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableDirectoryDataAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableDirectoryDataAccessOrStr](amazon_directory_service/models/enums/x_amz_target_enable_directory_data_access.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [EnableDirectoryDataAccessErrorBody](amazon_directory_service/errors/enable_directory_data_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableDirectoryDataAccessErrorBody](amazon_directory_service/errors/enable_directory_data_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groupmemberships

> Source: [Groupmemberships](amazon_directory_service/apis/groupmemberships.py)

<details>
<summary><code>def add_group_member(directory_id: str, *, body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddGroupMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an existing user, group, or computer as a group member.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groupmemberships.with_raw_response.add_group_member(
    "some example string",
    body=GroupMembershipsAddGroupMemberRequest(
        group_name="Marketing",
        member_name="Pat Candella",
        member_realm="europe.example.com",
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddGroupMemberErrorBody
```

**Async**

```python
result = await async_client.groupmemberships.with_raw_response.add_group_member(
    "some example string",
    body=GroupMembershipsAddGroupMemberRequest(
        group_name="Marketing",
        member_name="Pat Candella",
        member_realm="europe.example.com",
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddGroupMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupMembershipsAddGroupMemberRequest](amazon_directory_service/models/group_memberships_add_group_member_request.py) \| [GroupMembershipsAddGroupMemberRequestDict](amazon_directory_service/models/group_memberships_add_group_member_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [AddGroupMemberErrorBody](amazon_directory_service/errors/add_group_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AddGroupMemberErrorBody](amazon_directory_service/errors/add_group_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_members(directory_id: str, *, body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupMembersResult, ListGroupMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns member information for the specified group. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the ListGroupMembers.NextToken member contains a token that you pass in the next call to ListGroupMembers. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groupmemberships.with_raw_response.list_group_members(
    "some example string",
    body=GroupMembershipsListGroupMembersRequest(
        realm="examplecorp.com", member_realm="example.local", sam_account_name="marketing"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupMembersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupMembersErrorBody
```

**Async**

```python
result = await async_client.groupmemberships.with_raw_response.list_group_members(
    "some example string",
    body=GroupMembershipsListGroupMembersRequest(
        realm="examplecorp.com", member_realm="example.local", sam_account_name="marketing"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupMembersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupMembershipsListGroupMembersRequest](amazon_directory_service/models/group_memberships_list_group_members_request.py) \| [GroupMembershipsListGroupMembersRequestDict](amazon_directory_service/models/group_memberships_list_group_members_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[ListGroupMembersResult](amazon_directory_service/models/list_group_members_result.py), [ListGroupMembersErrorBody](amazon_directory_service/errors/list_group_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupMembersResult](amazon_directory_service/models/list_group_members_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupMembersErrorBody](amazon_directory_service/errors/list_group_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups_for_member(directory_id: str, *, body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupsForMemberResult, ListGroupsForMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns group information for the specified member. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the ListGroupsForMember.NextToken member contains a token that you pass in the next call to ListGroupsForMember. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groupmemberships.with_raw_response.list_groups_for_member(
    "some example string",
    body=GroupMembershipsListGroupsForMemberRequest(
        realm="examplecorp.com", member_realm="example.local", sam_account_name="twhitlock"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsForMemberResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsForMemberErrorBody
```

**Async**

```python
result = await async_client.groupmemberships.with_raw_response.list_groups_for_member(
    "some example string",
    body=GroupMembershipsListGroupsForMemberRequest(
        realm="examplecorp.com", member_realm="example.local", sam_account_name="twhitlock"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsForMemberResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsForMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the member. |
| <code>body</code> | <code>[GroupMembershipsListGroupsForMemberRequest](amazon_directory_service/models/group_memberships_list_groups_for_member_request.py) \| [GroupMembershipsListGroupsForMemberRequestDict](amazon_directory_service/models/group_memberships_list_groups_for_member_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[ListGroupsForMemberResult](amazon_directory_service/models/list_groups_for_member_result.py), [ListGroupsForMemberErrorBody](amazon_directory_service/errors/list_groups_for_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupsForMemberResult](amazon_directory_service/models/list_groups_for_member_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupsForMemberErrorBody](amazon_directory_service/errors/list_groups_for_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_group_member(directory_id: str, *, body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveGroupMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a member from a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groupmemberships.with_raw_response.remove_group_member(
    "some example string",
    body=GroupMembershipsRemoveGroupMemberRequest(
        group_name="DevOps",
        member_name="Pat Candella",
        member_realm="example.local",
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveGroupMemberErrorBody
```

**Async**

```python
result = await async_client.groupmemberships.with_raw_response.remove_group_member(
    "some example string",
    body=GroupMembershipsRemoveGroupMemberRequest(
        group_name="DevOps",
        member_name="Pat Candella",
        member_realm="example.local",
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveGroupMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the member. |
| <code>body</code> | <code>[GroupMembershipsRemoveGroupMemberRequest](amazon_directory_service/models/group_memberships_remove_group_member_request.py) \| [GroupMembershipsRemoveGroupMemberRequestDict](amazon_directory_service/models/group_memberships_remove_group_member_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveGroupMemberErrorBody](amazon_directory_service/errors/remove_group_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RemoveGroupMemberErrorBody](amazon_directory_service/errors/remove_group_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groups

> Source: [Groups](amazon_directory_service/apis/groups.py)

<details>
<summary><code>def create_group(directory_id: str, *, body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupResult, CreateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.create_group(
    "some example string",
    body=GroupsCreateGroupRequest(
        sam_account_name="AcctngMail",
        group_type=GroupType.DISTRIBUTION,
        group_scope=GroupScopeGroupsCreateGroupRequest.DOMAIN_LOCAL,
        other_attributes={
            "displayName": AttributeValue(s="Acctng-mailing-list"),
            "description": AttributeValue(s="Accounting dept mailing list"),
        },
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.create_group(
    "some example string",
    body=GroupsCreateGroupRequest(
        sam_account_name="AcctngMail",
        group_type=GroupType.DISTRIBUTION,
        group_scope=GroupScopeGroupsCreateGroupRequest.DOMAIN_LOCAL,
        other_attributes={
            "displayName": AttributeValue(s="Acctng-mailing-list"),
            "description": AttributeValue(s="Accounting dept mailing list"),
        },
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupsCreateGroupRequest](amazon_directory_service/models/groups_create_group_request.py) \| [GroupsCreateGroupRequestDict](amazon_directory_service/models/groups_create_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[CreateGroupResult](amazon_directory_service/models/create_group_result.py), [CreateGroupErrorBody](amazon_directory_service/errors/create_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupResult](amazon_directory_service/models/create_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupErrorBody](amazon_directory_service/errors/create_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(directory_id: str, *, body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.delete_group(
    "some example string",
    body=GroupsDeleteGroupRequest(sam_account_name="marketing", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.delete_group(
    "some example string",
    body=GroupsDeleteGroupRequest(sam_account_name="marketing", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupsDeleteGroupRequest](amazon_directory_service/models/groups_delete_group_request.py) \| [GroupsDeleteGroupRequestDict](amazon_directory_service/models/groups_delete_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGroupErrorBody](amazon_directory_service/errors/delete_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGroupErrorBody](amazon_directory_service/errors/delete_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_group(directory_id: str, *, body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeGroupResult, DescribeGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.describe_group(
    "some example string",
    body=GroupsDescribeGroupRequest(
        realm="example.domain.com",
        sam_account_name="DevOpsMail",
        other_attributes=["displayName", "description", "objectGUID"],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.describe_group(
    "some example string",
    body=GroupsDescribeGroupRequest(
        realm="example.domain.com",
        sam_account_name="DevOpsMail",
        other_attributes=["displayName", "description", "objectGUID"],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGroupResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The Identifier (ID) of the directory associated with the group. |
| <code>body</code> | <code>[GroupsDescribeGroupRequest](amazon_directory_service/models/groups_describe_group_request.py) \| [GroupsDescribeGroupRequestDict](amazon_directory_service/models/groups_describe_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[DescribeGroupResult](amazon_directory_service/models/describe_group_result.py), [DescribeGroupErrorBody](amazon_directory_service/errors/describe_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeGroupResult](amazon_directory_service/models/describe_group_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeGroupErrorBody](amazon_directory_service/errors/describe_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(directory_id: str, *, body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupsResult, ListGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns group information for the specified directory. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the ListGroups.NextToken member contains a token that you pass in the next call to ListGroups. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.list_groups(
    "some example string", body=GroupsListGroupsRequest(realm="examplecorp.com", next_token="123456", max_results=123)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.list_groups(
    "some example string", body=GroupsListGroupsRequest(realm="examplecorp.com", next_token="123456", max_results=123)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupsListGroupsRequest](amazon_directory_service/models/groups_list_groups_request.py) \| [GroupsListGroupsRequestDict](amazon_directory_service/models/groups_list_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[ListGroupsResult](amazon_directory_service/models/list_groups_result.py), [ListGroupsErrorBody](amazon_directory_service/errors/list_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupsResult](amazon_directory_service/models/list_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupsErrorBody](amazon_directory_service/errors/list_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_groups(directory_id: str, *, body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchGroupsResult, SearchGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches the specified directory for a group. You can find groups that match the SearchString parameter with the value of their attributes included in the SearchString parameter. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the SearchGroups.NextToken member contains a token that you pass in the next call to SearchGroups. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.search_groups(
    "some example string",
    body=GroupsSearchGroupsRequest(
        search_string="Security",
        search_attributes=["GroupScope"],
        realm="examplecorp.com",
        next_token="123456",
        max_results=123,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGroupsErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.search_groups(
    "some example string",
    body=GroupsSearchGroupsRequest(
        search_string="Security",
        search_attributes=["GroupScope"],
        realm="examplecorp.com",
        next_token="123456",
        max_results=123,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchGroupsResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupsSearchGroupsRequest](amazon_directory_service/models/groups_search_groups_request.py) \| [GroupsSearchGroupsRequestDict](amazon_directory_service/models/groups_search_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[SearchGroupsResult](amazon_directory_service/models/search_groups_result.py), [SearchGroupsErrorBody](amazon_directory_service/errors/search_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchGroupsResult](amazon_directory_service/models/search_groups_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchGroupsErrorBody](amazon_directory_service/errors/search_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(directory_id: str, *, body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates group information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.groups.with_raw_response.update_group(
    "some example string",
    body=GroupsUpdateGroupRequest(
        sam_account_name="GuestsLocal",
        group_type=GroupType.SECURITY,
        group_scope=GroupScope.GLOBAL,
        other_attributes={"preferredLanguage": AttributeValue(s="English"), "co": AttributeValue(s="US")},
        update_type=UpdateTypeAwsDirectoryServiceGroupsApi.REPLACE,
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

**Async**

```python
result = await async_client.groups.with_raw_response.update_group(
    "some example string",
    body=GroupsUpdateGroupRequest(
        sam_account_name="GuestsLocal",
        group_type=GroupType.SECURITY,
        group_scope=GroupScope.GLOBAL,
        other_attributes={"preferredLanguage": AttributeValue(s="English"), "co": AttributeValue(s="US")},
        update_type=UpdateTypeAwsDirectoryServiceGroupsApi.REPLACE,
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the group. |
| <code>body</code> | <code>[GroupsUpdateGroupRequest](amazon_directory_service/models/groups_update_group_request.py) \| [GroupsUpdateGroupRequestDict](amazon_directory_service/models/groups_update_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateGroupErrorBody](amazon_directory_service/errors/update_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGroupErrorBody](amazon_directory_service/errors/update_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_directory_service/apis/operations.py)

<details>
<summary><code>def create_hybrid_ad(x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateHybridAdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon Web Services. You must have a successful directory assessment using StartADAssessment to validate your environment compatibility before you use this operation. Updates are applied asynchronously. Use DescribeDirectories to monitor the progress of directory creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_hybrid_ad(
    XAmzTargetCreateHybridAd.DIRECTORY_SERVICE_20150416_CREATE_HYBRID_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHybridAdErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_hybrid_ad(
    XAmzTargetCreateHybridAd.DIRECTORY_SERVICE_20150416_CREATE_HYBRID_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHybridAdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateHybridAdOrStr](amazon_directory_service/models/enums/x_amz_target_create_hybrid_ad.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [CreateHybridAdErrorBody](amazon_directory_service/errors/create_hybrid_ad_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateHybridAdErrorBody](amazon_directory_service/errors/create_hybrid_ad_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_hybrid_ad_update(x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeHybridAdUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about update activities for a hybrid directory. This operation provides details about configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_hybrid_ad_update(
    XAmzTargetDescribeHybridAdUpdate.DIRECTORY_SERVICE_20150416_DESCRIBE_HYBRID_AD_UPDATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHybridAdUpdateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_hybrid_ad_update(
    XAmzTargetDescribeHybridAdUpdate.DIRECTORY_SERVICE_20150416_DESCRIBE_HYBRID_AD_UPDATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHybridAdUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeHybridAdUpdateOrStr](amazon_directory_service/models/enums/x_amz_target_describe_hybrid_ad_update.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [DescribeHybridAdUpdateErrorBody](amazon_directory_service/errors/describe_hybrid_ad_update_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeHybridAdUpdateErrorBody](amazon_directory_service/errors/describe_hybrid_ad_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_from_snapshot2(x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreFromSnapshot2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a directory using an existing directory snapshot. When you restore a directory from a snapshot, any changes made to the directory after the snapshot date are overwritten. This action returns as soon as the restore operation is initiated. You can monitor the progress of the restore operation by calling the DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes to Active, the restore operation is complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.restore_from_snapshot2(
    XAmzTargetRestoreFromSnapshot.DIRECTORY_SERVICE_20150416_RESTORE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreFromSnapshot2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.restore_from_snapshot2(
    XAmzTargetRestoreFromSnapshot.DIRECTORY_SERVICE_20150416_RESTORE_FROM_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreFromSnapshot2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreFromSnapshotOrStr](amazon_directory_service/models/enums/x_amz_target_restore_from_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [RestoreFromSnapshot2ErrorBody](amazon_directory_service/errors/restore_from_snapshot2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreFromSnapshot2ErrorBody](amazon_directory_service/errors/restore_from_snapshot2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def share_directory2(x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ShareDirectory2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shares a specified directory (DirectoryId) in your Amazon Web Services account (directory owner) with another Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon Web Services account and from any Amazon VPC within an Amazon Web Services Region. When you share your Managed Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This shared directory contains the metadata to provide access to the directory within the directory owner account. The shared directory is visible in all VPCs in the directory consumer account. The ShareMethod parameter determines whether the specified directory can be shared between Amazon Web Services accounts inside the same Amazon Web Services organization (ORGANIZATIONS). It also determines whether you can share the directory with any other Amazon Web Services account either inside or outside of the organization (HANDSHAKE). The ShareNotes parameter is only used when HANDSHAKE is called, which sends a directory sharing request to the directory consumer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.share_directory2(
    XAmzTargetShareDirectory.DIRECTORY_SERVICE_20150416_SHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDirectory2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.share_directory2(
    XAmzTargetShareDirectory.DIRECTORY_SERVICE_20150416_SHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDirectory2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetShareDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_share_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [ShareDirectory2ErrorBody](amazon_directory_service/errors/share_directory2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ShareDirectory2ErrorBody](amazon_directory_service/errors/share_directory2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unshare_directory2(x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnshareDirectory2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the directory sharing between the directory owner and consumer accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unshare_directory2(
    XAmzTargetUnshareDirectory.DIRECTORY_SERVICE_20150416_UNSHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDirectory2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unshare_directory2(
    XAmzTargetUnshareDirectory.DIRECTORY_SERVICE_20150416_UNSHARE_DIRECTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDirectory2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnshareDirectoryOrStr](amazon_directory_service/models/enums/x_amz_target_unshare_directory.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UnshareDirectory2ErrorBody](amazon_directory_service/errors/unshare_directory2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnshareDirectory2ErrorBody](amazon_directory_service/errors/unshare_directory2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_hybrid_ad(x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateHybridAdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator account or modify self-managed instance settings. Updates are applied asynchronously. Use DescribeHybridADUpdate to monitor the progress of configuration changes. The InstanceIds must have a one-to-one correspondence with CustomerDnsIps, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with [i-10243420, i-10243410]. You must provide at least one update to UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_hybrid_ad(
    XAmzTargetUpdateHybridAd.DIRECTORY_SERVICE_20150416_UPDATE_HYBRID_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateHybridAdErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_hybrid_ad(
    XAmzTargetUpdateHybridAd.DIRECTORY_SERVICE_20150416_UPDATE_HYBRID_AD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateHybridAdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateHybridAdOrStr](amazon_directory_service/models/enums/x_amz_target_update_hybrid_ad.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [UpdateHybridAdErrorBody](amazon_directory_service/errors/update_hybrid_ad_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateHybridAdErrorBody](amazon_directory_service/errors/update_hybrid_ad_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_trust2(x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyTrust2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships. This action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify_trust2(
    XAmzTargetVerifyTrust.DIRECTORY_SERVICE_20150416_VERIFY_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyTrust2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify_trust2(
    XAmzTargetVerifyTrust.DIRECTORY_SERVICE_20150416_VERIFY_TRUST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyTrust2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyTrustOrStr](amazon_directory_service/models/enums/x_amz_target_verify_trust.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;None, [VerifyTrust2ErrorBody](amazon_directory_service/errors/verify_trust2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyTrust2ErrorBody](amazon_directory_service/errors/verify_trust2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_directory_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Users

> Source: [Users](amazon_directory_service/apis/users.py)

<details>
<summary><code>def create_user(directory_id: str, *, body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateUserResult, CreateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.create_user(
    "some example string",
    body=UsersCreateUserRequest(
        sam_account_name="pcandella",
        email_address="pcandella@exampledomain.com",
        given_name="Pat Candella",
        surname="Candella",
        other_attributes={"department": AttributeValue(s="HR"), "homePhone": AttributeValue(s="212-555-0100")},
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateUserResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.create_user(
    "some example string",
    body=UsersCreateUserRequest(
        sam_account_name="pcandella",
        email_address="pcandella@exampledomain.com",
        given_name="Pat Candella",
        surname="Candella",
        other_attributes={"department": AttributeValue(s="HR"), "homePhone": AttributeValue(s="212-555-0100")},
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateUserResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that’s associated with the user. |
| <code>body</code> | <code>[UsersCreateUserRequest](amazon_directory_service/models/users_create_user_request.py) \| [UsersCreateUserRequestDict](amazon_directory_service/models/users_create_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[CreateUserResult](amazon_directory_service/models/create_user_result.py), [CreateUserErrorBody](amazon_directory_service/errors/create_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateUserResult](amazon_directory_service/models/create_user_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateUserErrorBody](amazon_directory_service/errors/create_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(directory_id: str, *, body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.delete_user(
    "some example string",
    body=UsersDeleteUserRequest(sam_account_name="pcandella", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.delete_user(
    "some example string",
    body=UsersDeleteUserRequest(sam_account_name="pcandella", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersDeleteUserRequest](amazon_directory_service/models/users_delete_user_request.py) \| [UsersDeleteUserRequestDict](amazon_directory_service/models/users_delete_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteUserErrorBody](amazon_directory_service/errors/delete_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteUserErrorBody](amazon_directory_service/errors/delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user(directory_id: str, *, body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeUserResult, DescribeUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.describe_user(
    "some example string",
    body=UsersDescribeUserRequest(
        sam_account_name="twhitlock",
        other_attributes=["department", "manager", "ipPhone", "pwdLastSet"],
        realm="examplecorp.com",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeUserResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.describe_user(
    "some example string",
    body=UsersDescribeUserRequest(
        sam_account_name="twhitlock",
        other_attributes=["department", "manager", "ipPhone", "pwdLastSet"],
        realm="examplecorp.com",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeUserResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersDescribeUserRequest](amazon_directory_service/models/users_describe_user_request.py) \| [UsersDescribeUserRequestDict](amazon_directory_service/models/users_describe_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[DescribeUserResult](amazon_directory_service/models/describe_user_result.py), [DescribeUserErrorBody](amazon_directory_service/errors/describe_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeUserResult](amazon_directory_service/models/describe_user_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeUserErrorBody](amazon_directory_service/errors/describe_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_user(directory_id: str, *, body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisableUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates an active user account. For information about how to enable an inactive user account, see ResetUserPassword in the Directory Service API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.disable_user(
    "some example string",
    body=UsersDisableUserRequest(sam_account_name="twhitlock", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.disable_user(
    "some example string",
    body=UsersDisableUserRequest(sam_account_name="twhitlock", client_token="550e8400-e29b-41d4-a716-446655440000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersDisableUserRequest](amazon_directory_service/models/users_disable_user_request.py) \| [UsersDisableUserRequestDict](amazon_directory_service/models/users_disable_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DisableUserErrorBody](amazon_directory_service/errors/disable_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisableUserErrorBody](amazon_directory_service/errors/disable_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_users(directory_id: str, *, body: UsersListUsersRequest | UsersListUsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListUsersResult, ListUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns user information for the specified directory. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the ListUsers.NextToken member contains a token that you pass in the next call to ListUsers. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.list_users(
    "some example string", body=UsersListUsersRequest(realm="examplecorp.com")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUsersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.list_users(
    "some example string", body=UsersListUsersRequest(realm="examplecorp.com")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUsersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersListUsersRequest](amazon_directory_service/models/users_list_users_request.py) \| [UsersListUsersRequestDict](amazon_directory_service/models/users_list_users_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[ListUsersResult](amazon_directory_service/models/list_users_result.py), [ListUsersErrorBody](amazon_directory_service/errors/list_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListUsersResult](amazon_directory_service/models/list_users_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListUsersErrorBody](amazon_directory_service/errors/list_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_users(directory_id: str, *, body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchUsersResult, SearchUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches the specified directory for a user. You can find users that match the SearchString parameter with the value of their attributes included in the SearchString parameter. This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the SearchUsers.NextToken member contains a token that you pass in the next call to SearchUsers. This retrieves the next set of items. You can also specify a maximum number of return results with the MaxResults parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.search_users(
    "some example string",
    body=UsersSearchUsersRequest(realm="examplecorp.com", search_string="DevOps", search_attributes=["department"]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchUsersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchUsersErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.search_users(
    "some example string",
    body=UsersSearchUsersRequest(realm="examplecorp.com", search_string="DevOps", search_attributes=["department"]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchUsersResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersSearchUsersRequest](amazon_directory_service/models/users_search_users_request.py) \| [UsersSearchUsersRequestDict](amazon_directory_service/models/users_search_users_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;[SearchUsersResult](amazon_directory_service/models/search_users_result.py), [SearchUsersErrorBody](amazon_directory_service/errors/search_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchUsersResult](amazon_directory_service/models/search_users_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchUsersErrorBody](amazon_directory_service/errors/search_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user(directory_id: str, *, body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates user information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.users.with_raw_response.update_user(
    "some example string",
    body=UsersUpdateUserRequest(
        sam_account_name="twhitlock",
        email_address="twhitlock@examplecorp.com",
        given_name="Terry",
        surname="Whitlock",
        other_attributes={
            "telephoneNumber": AttributeValue(s="212-555-1111"),
            "homePhone": AttributeValue(s="333-333-3333"),
            "physicalDeliveryOfficeName": AttributeValue(s="Example Company"),
            "streetAddress": AttributeValue(s="123 Any Street"),
            "postalCode": AttributeValue(s="54321"),
            "st": AttributeValue(s="WA"),
            "co": AttributeValue(s="US"),
        },
        update_type=UpdateTypeAwsDirectoryServiceGroupsApi.ADD,
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserErrorBody
```

**Async**

```python
result = await async_client.users.with_raw_response.update_user(
    "some example string",
    body=UsersUpdateUserRequest(
        sam_account_name="twhitlock",
        email_address="twhitlock@examplecorp.com",
        given_name="Terry",
        surname="Whitlock",
        other_attributes={
            "telephoneNumber": AttributeValue(s="212-555-1111"),
            "homePhone": AttributeValue(s="333-333-3333"),
            "physicalDeliveryOfficeName": AttributeValue(s="Example Company"),
            "streetAddress": AttributeValue(s="123 Any Street"),
            "postalCode": AttributeValue(s="54321"),
            "st": AttributeValue(s="WA"),
            "co": AttributeValue(s="US"),
        },
        update_type=UpdateTypeAwsDirectoryServiceGroupsApi.ADD,
        client_token="550e8400-e29b-41d4-a716-446655440000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>directory_id</code> | <code>str</code> | The identifier (ID) of the directory that's associated with the user. |
| <code>body</code> | <code>[UsersUpdateUserRequest](amazon_directory_service/models/users_update_user_request.py) \| [UsersUpdateUserRequestDict](amazon_directory_service/models/users_update_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_directory_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_directory_service/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateUserErrorBody](amazon_directory_service/errors/update_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateUserErrorBody](amazon_directory_service/errors/update_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DirectoryUnavailableException](amazon_directory_service/models/directory_unavailable_exception.py)</code> |
| 403 | <code>[DsDataAccessDeniedException](amazon_directory_service/models/ds_data_access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_directory_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_directory_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_directory_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_directory_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_directory_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

