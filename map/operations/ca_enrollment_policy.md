<!-- Generated file — do not edit; regenerated with the SDK. -->

# CaEnrollmentPolicy — operations

Accessor: `client.ca_enrollment_policy` · Source: `amazon_directory_service/apis/ca_enrollment_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ca_enrollment_policy.describe_ca_enrollment_policy

- **Route**: `POST /#DescribeCAEnrollmentPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ca_enrollment_policy(x_amz_target: XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCaEnrollmentPolicyErrorBody]`
- **Error**: `DescribeCaEnrollmentPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr` | `amazon_directory_service/models/enums/x_amz_target_aws_directory_service_ca_enrollment_policy_api.py` |
| `DescribeCaEnrollmentPolicyErrorBody` | `amazon_directory_service/errors/describe_ca_enrollment_policy_error.py` |

### client.ca_enrollment_policy.disable_ca_enrollment_policy

- **Route**: `POST /#DisableCAEnrollmentPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_ca_enrollment_policy(x_amz_target: XAmzTargetDisableCaEnrollmentPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableCaEnrollmentPolicyErrorBody]`
- **Error**: `DisableCaEnrollmentPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableCaEnrollmentPolicyOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_ca_enrollment_policy.py` |
| `DisableCaEnrollmentPolicyErrorBody` | `amazon_directory_service/errors/disable_ca_enrollment_policy_error.py` |

### client.ca_enrollment_policy.enable_ca_enrollment_policy

- **Route**: `POST /#EnableCAEnrollmentPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ca_enrollment_policy(x_amz_target: XAmzTargetEnableCaEnrollmentPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableCaEnrollmentPolicyErrorBody]`
- **Error**: `EnableCaEnrollmentPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableCaEnrollmentPolicyOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_ca_enrollment_policy.py` |
| `EnableCaEnrollmentPolicyErrorBody` | `amazon_directory_service/errors/enable_ca_enrollment_policy_error.py` |

