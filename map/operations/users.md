<!-- Generated file — do not edit; regenerated with the SDK. -->

# Users — operations

Accessor: `client.users` · Source: `amazon_directory_service/apis/users.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.users.create_user

- **Route**: `POST /Users/CreateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def create_user(directory_id: str, *, body: UsersCreateUserRequest | UsersCreateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `CreateUserResult`
- **Returns (raw)**: `ApiResult[CreateUserResult, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersCreateUserRequest` | `amazon_directory_service/models/users_create_user_request.py` |
| `UsersCreateUserRequestDict` | `amazon_directory_service/models/users_create_user_request.py` |
| `CreateUserResult` | `amazon_directory_service/models/create_user_result.py` |
| `CreateUserErrorBody` | `amazon_directory_service/errors/create_user_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.delete_user

- **Route**: `POST /Users/DeleteUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def delete_user(directory_id: str, *, body: UsersDeleteUserRequest | UsersDeleteUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDeleteUserRequest` | `amazon_directory_service/models/users_delete_user_request.py` |
| `UsersDeleteUserRequestDict` | `amazon_directory_service/models/users_delete_user_request.py` |
| `DeleteUserErrorBody` | `amazon_directory_service/errors/delete_user_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.describe_user

- **Route**: `POST /Users/DescribeUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def describe_user(directory_id: str, *, body: UsersDescribeUserRequest | UsersDescribeUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `DescribeUserResult`
- **Returns (raw)**: `ApiResult[DescribeUserResult, DescribeUserErrorBody]`
- **Error**: `DescribeUserErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDescribeUserRequest` | `amazon_directory_service/models/users_describe_user_request.py` |
| `UsersDescribeUserRequestDict` | `amazon_directory_service/models/users_describe_user_request.py` |
| `DescribeUserResult` | `amazon_directory_service/models/describe_user_result.py` |
| `DescribeUserErrorBody` | `amazon_directory_service/errors/describe_user_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.disable_user

- **Route**: `POST /Users/DisableUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def disable_user(directory_id: str, *, body: UsersDisableUserRequest | UsersDisableUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisableUserErrorBody]`
- **Error**: `DisableUserErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDisableUserRequest` | `amazon_directory_service/models/users_disable_user_request.py` |
| `UsersDisableUserRequestDict` | `amazon_directory_service/models/users_disable_user_request.py` |
| `DisableUserErrorBody` | `amazon_directory_service/errors/disable_user_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.list_users

- **Route**: `POST /Users/ListUsers`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def list_users(directory_id: str, *, body: UsersListUsersRequest | UsersListUsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `ListUsersResult`
- **Returns (raw)**: `ApiResult[ListUsersResult, ListUsersErrorBody]`
- **Error**: `ListUsersErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersListUsersRequest` | `amazon_directory_service/models/users_list_users_request.py` |
| `UsersListUsersRequestDict` | `amazon_directory_service/models/users_list_users_request.py` |
| `ListUsersResult` | `amazon_directory_service/models/list_users_result.py` |
| `ListUsersErrorBody` | `amazon_directory_service/errors/list_users_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.search_users

- **Route**: `POST /Users/SearchUsers`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def search_users(directory_id: str, *, body: UsersSearchUsersRequest | UsersSearchUsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `SearchUsersResult`
- **Returns (raw)**: `ApiResult[SearchUsersResult, SearchUsersErrorBody]`
- **Error**: `SearchUsersErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersSearchUsersRequest` | `amazon_directory_service/models/users_search_users_request.py` |
| `UsersSearchUsersRequestDict` | `amazon_directory_service/models/users_search_users_request.py` |
| `SearchUsersResult` | `amazon_directory_service/models/search_users_result.py` |
| `SearchUsersErrorBody` | `amazon_directory_service/errors/search_users_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

### client.users.update_user

- **Route**: `POST /Users/UpdateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_directory_service_groupmemberships_api`
- **Signature**: `def update_user(directory_id: str, *, body: UsersUpdateUserRequest | UsersUpdateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `directory_id`
- **Params**: `directory_id` — query `DirectoryId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateUserErrorBody]`
- **Error**: `UpdateUserErrorBody` — **Case A (typed)**
- **Error arms**: `DirectoryUnavailableException` [400] · `DsDataAccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersUpdateUserRequest` | `amazon_directory_service/models/users_update_user_request.py` |
| `UsersUpdateUserRequestDict` | `amazon_directory_service/models/users_update_user_request.py` |
| `UpdateUserErrorBody` | `amazon_directory_service/errors/update_user_error.py` |
| `DirectoryUnavailableException` | `amazon_directory_service/models/directory_unavailable_exception.py` |
| `DsDataAccessDeniedException` | `amazon_directory_service/models/ds_data_access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_directory_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_directory_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_directory_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_directory_service/models/internal_server_exception.py` |

