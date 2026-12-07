<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groupmemberships — operations

Accessor: `client.groupmemberships` · Source: `amazon_directory_service/apis/groupmemberships.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groupmemberships.add_group_member

- **Route**: `POST /GroupMemberships/AddGroupMember`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def add_group_member(directory_id: str, *, body: GroupMembershipsAddGroupMemberRequest | GroupMembershipsAddGroupMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddGroupMemberErrorBody]`
- **Error**: `AddGroupMemberErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembershipsAddGroupMemberRequest` | `amazon_directory_service/models/group_memberships_add_group_member_request.py` |
| `GroupMembershipsAddGroupMemberRequestDict` | `amazon_directory_service/models/group_memberships_add_group_member_request.py` |
| `AddGroupMemberErrorBody` | `amazon_directory_service/errors/add_group_member_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groupmemberships.list_group_members

- **Route**: `POST /GroupMemberships/ListGroupMembers`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def list_group_members(directory_id: str, *, body: GroupMembershipsListGroupMembersRequest | GroupMembershipsListGroupMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `ListGroupMembersResult`
- **Returns (raw)**: `ApiResult[ListGroupMembersResult, ListGroupMembersErrorBody]`
- **Error**: `ListGroupMembersErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembershipsListGroupMembersRequest` | `amazon_directory_service/models/group_memberships_list_group_members_request.py` |
| `GroupMembershipsListGroupMembersRequestDict` | `amazon_directory_service/models/group_memberships_list_group_members_request.py` |
| `ListGroupMembersResult` | `amazon_directory_service/models/list_group_members_result.py` |
| `ListGroupMembersErrorBody` | `amazon_directory_service/errors/list_group_members_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groupmemberships.list_groups_for_member

- **Route**: `POST /GroupMemberships/ListGroupsForMember`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def list_groups_for_member(directory_id: str, *, body: GroupMembershipsListGroupsForMemberRequest | GroupMembershipsListGroupsForMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `ListGroupsForMemberResult`
- **Returns (raw)**: `ApiResult[ListGroupsForMemberResult, ListGroupsForMemberErrorBody]`
- **Error**: `ListGroupsForMemberErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembershipsListGroupsForMemberRequest` | `amazon_directory_service/models/group_memberships_list_groups_for_member_request.py` |
| `GroupMembershipsListGroupsForMemberRequestDict` | `amazon_directory_service/models/group_memberships_list_groups_for_member_request.py` |
| `ListGroupsForMemberResult` | `amazon_directory_service/models/list_groups_for_member_result.py` |
| `ListGroupsForMemberErrorBody` | `amazon_directory_service/errors/list_groups_for_member_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.groupmemberships.remove_group_member

- **Route**: `POST /GroupMemberships/RemoveGroupMember`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def remove_group_member(directory_id: str, *, body: GroupMembershipsRemoveGroupMemberRequest | GroupMembershipsRemoveGroupMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveGroupMemberErrorBody]`
- **Error**: `RemoveGroupMemberErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembershipsRemoveGroupMemberRequest` | `amazon_directory_service/models/group_memberships_remove_group_member_request.py` |
| `GroupMembershipsRemoveGroupMemberRequestDict` | `amazon_directory_service/models/group_memberships_remove_group_member_request.py` |
| `RemoveGroupMemberErrorBody` | `amazon_directory_service/errors/remove_group_member_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

