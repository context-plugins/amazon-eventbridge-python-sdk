<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApiDestinationApi — operations

Accessor: `client.api_destination_api` · Source: `amazon_eventbridge/apis/api_destination_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api_destination_api.create_api_destination

- **Route**: `POST /#CreateApiDestination`
- **Auth**: `sigv4`
- **Signature**: `def create_api_destination(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApiDestinationErrorBody]`
- **Error**: `CreateApiDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_eventbridge/models/enums/x_amz_target.py` |
| `CreateApiDestinationErrorBody` | `amazon_eventbridge/errors/create_api_destination_error.py` |

### client.api_destination_api.delete_api_destination

- **Route**: `POST /#DeleteApiDestination`
- **Auth**: `sigv4`
- **Signature**: `def delete_api_destination(x_amz_target: XAmzTargetDeleteApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApiDestinationErrorBody]`
- **Error**: `DeleteApiDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApiDestinationOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_api_destination.py` |
| `DeleteApiDestinationErrorBody` | `amazon_eventbridge/errors/delete_api_destination_error.py` |

### client.api_destination_api.describe_api_destination

- **Route**: `POST /#DescribeApiDestination`
- **Auth**: `sigv4`
- **Signature**: `def describe_api_destination(x_amz_target: XAmzTargetDescribeApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApiDestinationErrorBody]`
- **Error**: `DescribeApiDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApiDestinationOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_api_destination.py` |
| `DescribeApiDestinationErrorBody` | `amazon_eventbridge/errors/describe_api_destination_error.py` |

### client.api_destination_api.list_api_destinations

- **Route**: `POST /#ListApiDestinations`
- **Auth**: `sigv4`
- **Signature**: `def list_api_destinations(x_amz_target: XAmzTargetListApiDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApiDestinationsErrorBody]`
- **Error**: `ListApiDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApiDestinationsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_api_destinations.py` |
| `ListApiDestinationsErrorBody` | `amazon_eventbridge/errors/list_api_destinations_error.py` |

### client.api_destination_api.update_api_destination

- **Route**: `POST /#UpdateApiDestination`
- **Auth**: `sigv4`
- **Signature**: `def update_api_destination(x_amz_target: XAmzTargetUpdateApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApiDestinationErrorBody]`
- **Error**: `UpdateApiDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApiDestinationOrStr` | `amazon_eventbridge/models/enums/x_amz_target_update_api_destination.py` |
| `UpdateApiDestinationErrorBody` | `amazon_eventbridge/errors/update_api_destination_error.py` |

