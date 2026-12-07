<!-- Generated file — do not edit; regenerated with the SDK. -->

# Archives — operations

Accessor: `client.archives` · Source: `amazon_eventbridge/apis/archives.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.archives.create_archive

- **Route**: `POST /#CreateArchive`
- **Auth**: `sigv4`
- **Signature**: `def create_archive(x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateArchiveErrorBody]`
- **Error**: `CreateArchiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeArchivesApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_archives_api.py` |
| `CreateArchiveErrorBody` | `amazon_eventbridge/errors/create_archive_error.py` |

### client.archives.delete_archive

- **Route**: `POST /#DeleteArchive`
- **Auth**: `sigv4`
- **Signature**: `def delete_archive(x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteArchiveErrorBody]`
- **Error**: `DeleteArchiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteArchiveOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_archive.py` |
| `DeleteArchiveErrorBody` | `amazon_eventbridge/errors/delete_archive_error.py` |

### client.archives.describe_archive

- **Route**: `POST /#DescribeArchive`
- **Auth**: `sigv4`
- **Signature**: `def describe_archive(x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeArchiveErrorBody]`
- **Error**: `DescribeArchiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeArchiveOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_archive.py` |
| `DescribeArchiveErrorBody` | `amazon_eventbridge/errors/describe_archive_error.py` |

### client.archives.list_archives

- **Route**: `POST /#ListArchives`
- **Auth**: `sigv4`
- **Signature**: `def list_archives(x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListArchivesErrorBody]`
- **Error**: `ListArchivesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListArchivesOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_archives.py` |
| `ListArchivesErrorBody` | `amazon_eventbridge/errors/list_archives_error.py` |

### client.archives.update_archive

- **Route**: `POST /#UpdateArchive`
- **Auth**: `sigv4`
- **Signature**: `def update_archive(x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateArchiveErrorBody]`
- **Error**: `UpdateArchiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateArchiveOrStr` | `amazon_eventbridge/models/enums/x_amz_target_update_archive.py` |
| `UpdateArchiveErrorBody` | `amazon_eventbridge/errors/update_archive_error.py` |

