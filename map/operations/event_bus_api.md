<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventBusApi — operations

Accessor: `client.event_bus_api` · Source: `amazon_eventbridge/apis/event_bus_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_bus_api.create_event_bus

- **Route**: `POST /#CreateEventBus`
- **Auth**: `sigv4`
- **Signature**: `def create_event_bus(x_amz_target: XAmzTargetAmazonEventBridgeEventBusApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEventBusErrorBody]`
- **Error**: `CreateEventBusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeEventBusApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_event_bus_api.py` |
| `CreateEventBusErrorBody` | `amazon_eventbridge/errors/create_event_bus_error.py` |

### client.event_bus_api.delete_event_bus

- **Route**: `POST /#DeleteEventBus`
- **Auth**: `sigv4`
- **Signature**: `def delete_event_bus(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventBusErrorBody]`
- **Error**: `DeleteEventBusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_event_bus.py` |
| `DeleteEventBusErrorBody` | `amazon_eventbridge/errors/delete_event_bus_error.py` |

### client.event_bus_api.describe_event_bus

- **Route**: `POST /#DescribeEventBus`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_bus(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventBusErrorBody]`
- **Error**: `DescribeEventBusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_event_bus.py` |
| `DescribeEventBusErrorBody` | `amazon_eventbridge/errors/describe_event_bus_error.py` |

### client.event_bus_api.update_event_bus

- **Route**: `POST /#UpdateEventBus`
- **Auth**: `sigv4`
- **Signature**: `def update_event_bus(x_amz_target: XAmzTargetUpdateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEventBusErrorBody]`
- **Error**: `UpdateEventBusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_update_event_bus.py` |
| `UpdateEventBusErrorBody` | `amazon_eventbridge/errors/update_event_bus_error.py` |

