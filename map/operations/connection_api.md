<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectionApi — operations

Accessor: `client.connection_api` · Source: `amazon_eventbridge/apis/connection_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connection_api.create_connection

- **Route**: `POST /#CreateConnection`
- **Auth**: `sigv4`
- **Signature**: `def create_connection(x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateConnectionErrorBody]`
- **Error**: `CreateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeConnectionApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_connection_api.py` |
| `CreateConnectionErrorBody` | `amazon_eventbridge/errors/create_connection_error.py` |

### client.connection_api.delete_connection

- **Route**: `POST /#DeleteConnection`
- **Auth**: `sigv4`
- **Signature**: `def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConnectionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_connection.py` |
| `DeleteConnectionErrorBody` | `amazon_eventbridge/errors/delete_connection_error.py` |

### client.connection_api.describe_connection

- **Route**: `POST /#DescribeConnection`
- **Auth**: `sigv4`
- **Signature**: `def describe_connection(x_amz_target: XAmzTargetDescribeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConnectionErrorBody]`
- **Error**: `DescribeConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConnectionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_connection.py` |
| `DescribeConnectionErrorBody` | `amazon_eventbridge/errors/describe_connection_error.py` |

### client.connection_api.list_connections

- **Route**: `POST /#ListConnections`
- **Auth**: `sigv4`
- **Signature**: `def list_connections(x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListConnectionsErrorBody]`
- **Error**: `ListConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListConnectionsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_connections.py` |
| `ListConnectionsErrorBody` | `amazon_eventbridge/errors/list_connections_error.py` |

### client.connection_api.update_connection

- **Route**: `POST /#UpdateConnection`
- **Auth**: `sigv4`
- **Signature**: `def update_connection(x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateConnectionErrorBody]`
- **Error**: `UpdateConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateConnectionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_update_connection.py` |
| `UpdateConnectionErrorBody` | `amazon_eventbridge/errors/update_connection_error.py` |

