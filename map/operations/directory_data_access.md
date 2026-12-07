<!-- Generated file — do not edit; regenerated with the SDK. -->

# DirectoryDataAccess — operations

Accessor: `client.directory_data_access` · Source: `amazon_directory_service/apis/directory_data_access.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.directory_data_access.describe_directory_data_access

- **Route**: `POST /#DescribeDirectoryDataAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_directory_data_access(x_amz_target: XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDirectoryDataAccessErrorBody]`
- **Error**: `DescribeDirectoryDataAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr` | `amazon_directory_service/models/enums/x_amz_target_aws_directory_service_directory_data_access_api.py` |
| `DescribeDirectoryDataAccessErrorBody` | `amazon_directory_service/errors/describe_directory_data_access_error.py` |

### client.directory_data_access.disable_directory_data_access

- **Route**: `POST /#DisableDirectoryDataAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_directory_data_access(x_amz_target: XAmzTargetDisableDirectoryDataAccessOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableDirectoryDataAccessErrorBody]`
- **Error**: `DisableDirectoryDataAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableDirectoryDataAccessOrStr` | `amazon_directory_service/models/enums/x_amz_target_disable_directory_data_access.py` |
| `DisableDirectoryDataAccessErrorBody` | `amazon_directory_service/errors/disable_directory_data_access_error.py` |

### client.directory_data_access.enable_directory_data_access

- **Route**: `POST /#EnableDirectoryDataAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_directory_data_access(x_amz_target: XAmzTargetEnableDirectoryDataAccessOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableDirectoryDataAccessErrorBody]`
- **Error**: `EnableDirectoryDataAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableDirectoryDataAccessOrStr` | `amazon_directory_service/models/enums/x_amz_target_enable_directory_data_access.py` |
| `EnableDirectoryDataAccessErrorBody` | `amazon_directory_service/errors/enable_directory_data_access_error.py` |

