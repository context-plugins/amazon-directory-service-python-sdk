<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_directory_service/apis/operations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_hybrid_ad

- **Route**: `POST /#CreateHybridAD`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_hybrid_ad(x_amz_target: XAmzTargetCreateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateHybridAdErrorBody]`
- **Error**: `CreateHybridAdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateHybridAdOrStr` | `amazon_directory_service/models/enums/x_amz_target_create_hybrid_ad.py` |
| `CreateHybridAdErrorBody` | `amazon_directory_service/errors/create_hybrid_ad_error.py` |

### client.operations.describe_hybrid_ad_update

- **Route**: `POST /#DescribeHybridADUpdate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_hybrid_ad_update(x_amz_target: XAmzTargetDescribeHybridAdUpdateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeHybridAdUpdateErrorBody]`
- **Error**: `DescribeHybridAdUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeHybridAdUpdateOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_hybrid_ad_update.py` |
| `DescribeHybridAdUpdateErrorBody` | `amazon_directory_service/errors/describe_hybrid_ad_update_error.py` |

### client.operations.restore_from_snapshot2

- **Route**: `POST /#RestoreFromSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_from_snapshot2(x_amz_target: XAmzTargetRestoreFromSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreFromSnapshot2ErrorBody]`
- **Error**: `RestoreFromSnapshot2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreFromSnapshotOrStr` | `amazon_directory_service/models/enums/x_amz_target_restore_from_snapshot.py` |
| `RestoreFromSnapshot2ErrorBody` | `amazon_directory_service/errors/restore_from_snapshot2_error.py` |

### client.operations.share_directory2

- **Route**: `POST /#ShareDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def share_directory2(x_amz_target: XAmzTargetShareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ShareDirectory2ErrorBody]`
- **Error**: `ShareDirectory2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetShareDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_share_directory.py` |
| `ShareDirectory2ErrorBody` | `amazon_directory_service/errors/share_directory2_error.py` |

### client.operations.unshare_directory2

- **Route**: `POST /#UnshareDirectory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unshare_directory2(x_amz_target: XAmzTargetUnshareDirectoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnshareDirectory2ErrorBody]`
- **Error**: `UnshareDirectory2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnshareDirectoryOrStr` | `amazon_directory_service/models/enums/x_amz_target_unshare_directory.py` |
| `UnshareDirectory2ErrorBody` | `amazon_directory_service/errors/unshare_directory2_error.py` |

### client.operations.update_hybrid_ad

- **Route**: `POST /#UpdateHybridAD`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_hybrid_ad(x_amz_target: XAmzTargetUpdateHybridAdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateHybridAdErrorBody]`
- **Error**: `UpdateHybridAdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateHybridAdOrStr` | `amazon_directory_service/models/enums/x_amz_target_update_hybrid_ad.py` |
| `UpdateHybridAdErrorBody` | `amazon_directory_service/errors/update_hybrid_ad_error.py` |

### client.operations.verify_trust2

- **Route**: `POST /#VerifyTrust`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def verify_trust2(x_amz_target: XAmzTargetVerifyTrustOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyTrust2ErrorBody]`
- **Error**: `VerifyTrust2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyTrustOrStr` | `amazon_directory_service/models/enums/x_amz_target_verify_trust.py` |
| `VerifyTrust2ErrorBody` | `amazon_directory_service/errors/verify_trust2_error.py` |

