<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groups — operations

Accessor: `client.groups` · Source: `amazon_directory_service/apis/groups.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groups.create_group

- **Route**: `POST /Groups/CreateGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def create_group(directory_id: str, *, body: GroupsCreateGroupRequest | GroupsCreateGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `CreateGroupResult`
- **Returns (raw)**: `ApiResult[CreateGroupResult, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsCreateGroupRequest` | `amazon_directory_service/models/groups_create_group_request.py` |
| `GroupsCreateGroupRequestDict` | `amazon_directory_service/models/groups_create_group_request.py` |
| `CreateGroupResult` | `amazon_directory_service/models/create_group_result.py` |
| `CreateGroupErrorBody` | `amazon_directory_service/errors/create_group_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groups.delete_group

- **Route**: `POST /Groups/DeleteGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def delete_group(directory_id: str, *, body: GroupsDeleteGroupRequest | GroupsDeleteGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteGroupRequest` | `amazon_directory_service/models/groups_delete_group_request.py` |
| `GroupsDeleteGroupRequestDict` | `amazon_directory_service/models/groups_delete_group_request.py` |
| `DeleteGroupErrorBody` | `amazon_directory_service/errors/delete_group_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groups.describe_group

- **Route**: `POST /Groups/DescribeGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def describe_group(directory_id: str, *, body: GroupsDescribeGroupRequest | GroupsDescribeGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `DescribeGroupResult`
- **Returns (raw)**: `ApiResult[DescribeGroupResult, DescribeGroupErrorBody]`
- **Error**: `DescribeGroupErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDescribeGroupRequest` | `amazon_directory_service/models/groups_describe_group_request.py` |
| `GroupsDescribeGroupRequestDict` | `amazon_directory_service/models/groups_describe_group_request.py` |
| `DescribeGroupResult` | `amazon_directory_service/models/describe_group_result.py` |
| `DescribeGroupErrorBody` | `amazon_directory_service/errors/describe_group_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groups.list_groups

- **Route**: `POST /Groups/ListGroups`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def list_groups(directory_id: str, *, body: GroupsListGroupsRequest | GroupsListGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `ListGroupsResult`
- **Returns (raw)**: `ApiResult[ListGroupsResult, ListGroupsErrorBody]`
- **Error**: `ListGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsListGroupsRequest` | `amazon_directory_service/models/groups_list_groups_request.py` |
| `GroupsListGroupsRequestDict` | `amazon_directory_service/models/groups_list_groups_request.py` |
| `ListGroupsResult` | `amazon_directory_service/models/list_groups_result.py` |
| `ListGroupsErrorBody` | `amazon_directory_service/errors/list_groups_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groups.search_groups

- **Route**: `POST /Groups/SearchGroups`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def search_groups(directory_id: str, *, body: GroupsSearchGroupsRequest | GroupsSearchGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `SearchGroupsResult`
- **Returns (raw)**: `ApiResult[SearchGroupsResult, SearchGroupsErrorBody]`
- **Error**: `SearchGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsSearchGroupsRequest` | `amazon_directory_service/models/groups_search_groups_request.py` |
| `GroupsSearchGroupsRequestDict` | `amazon_directory_service/models/groups_search_groups_request.py` |
| `SearchGroupsResult` | `amazon_directory_service/models/search_groups_result.py` |
| `SearchGroupsErrorBody` | `amazon_directory_service/errors/search_groups_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groups.update_group

- **Route**: `POST /Groups/UpdateGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def update_group(directory_id: str, *, body: GroupsUpdateGroupRequest | GroupsUpdateGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateGroupErrorBody]`
- **Error**: `UpdateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsUpdateGroupRequest` | `amazon_directory_service/models/groups_update_group_request.py` |
| `GroupsUpdateGroupRequestDict` | `amazon_directory_service/models/groups_update_group_request.py` |
| `UpdateGroupErrorBody` | `amazon_directory_service/errors/update_group_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

