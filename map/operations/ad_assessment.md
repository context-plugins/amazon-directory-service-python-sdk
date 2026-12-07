<!-- Generated file — do not edit; regenerated with the SDK. -->

# AdAssessment — operations

Accessor: `client.ad_assessment` · Source: `amazon_directory_service/apis/ad_assessment.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ad_assessment.delete_ad_assessment

- **Route**: `POST /#DeleteADAssessment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ad_assessment(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAdAssessmentErrorBody]`
- **Error**: `DeleteAdAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_directory_service/models/enums/x_amz_target.py` |
| `DeleteAdAssessmentErrorBody` | `amazon_directory_service/errors/delete_ad_assessment_error.py` |

### client.ad_assessment.describe_ad_assessment

- **Route**: `POST /#DescribeADAssessment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ad_assessment(x_amz_target: XAmzTargetDescribeAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAdAssessmentErrorBody]`
- **Error**: `DescribeAdAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAdAssessmentOrStr` | `amazon_directory_service/models/enums/x_amz_target_describe_ad_assessment.py` |
| `DescribeAdAssessmentErrorBody` | `amazon_directory_service/errors/describe_ad_assessment_error.py` |

### client.ad_assessment.list_ad_assessments

- **Route**: `POST /#ListADAssessments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ad_assessments(x_amz_target: XAmzTargetListAdAssessmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAdAssessmentsErrorBody]`
- **Error**: `ListAdAssessmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAdAssessmentsOrStr` | `amazon_directory_service/models/enums/x_amz_target_list_ad_assessments.py` |
| `ListAdAssessmentsErrorBody` | `amazon_directory_service/errors/list_ad_assessments_error.py` |

### client.ad_assessment.start_ad_assessment

- **Route**: `POST /#StartADAssessment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_ad_assessment(x_amz_target: XAmzTargetStartAdAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartAdAssessmentErrorBody]`
- **Error**: `StartAdAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartAdAssessmentOrStr` | `amazon_directory_service/models/enums/x_amz_target_start_ad_assessment.py` |
| `StartAdAssessmentErrorBody` | `amazon_directory_service/errors/start_ad_assessment_error.py` |

