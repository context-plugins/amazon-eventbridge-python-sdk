<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventBuses — operations

Accessor: `client.event_buses` · Source: `amazon_eventbridge/apis/event_buses.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_buses.create_event_bus2

- **Route**: `POST /#CreateEventBus`
- **Auth**: `sigv4`
- **Signature**: `def create_event_bus2(x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEventBus2ErrorBody]`
- **Error**: `CreateEventBus2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_create_event_bus.py` |
| `CreateEventBus2ErrorBody` | `amazon_eventbridge/errors/create_event_bus2_error.py` |

### client.event_buses.delete_event_bus2

- **Route**: `POST /#DeleteEventBus`
- **Auth**: `sigv4`
- **Signature**: `def delete_event_bus2(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventBus2ErrorBody]`
- **Error**: `DeleteEventBus2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_event_bus.py` |
| `DeleteEventBus2ErrorBody` | `amazon_eventbridge/errors/delete_event_bus2_error.py` |

### client.event_buses.describe_event_bus2

- **Route**: `POST /#DescribeEventBus`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_bus2(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventBus2ErrorBody]`
- **Error**: `DescribeEventBus2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventBusOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_event_bus.py` |
| `DescribeEventBus2ErrorBody` | `amazon_eventbridge/errors/describe_event_bus2_error.py` |

### client.event_buses.list_event_buses

- **Route**: `POST /#ListEventBuses`
- **Auth**: `sigv4`
- **Signature**: `def list_event_buses(x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventBusesErrorBody]`
- **Error**: `ListEventBusesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeEventBusesApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_event_buses_api.py` |
| `ListEventBusesErrorBody` | `amazon_eventbridge/errors/list_event_buses_error.py` |

