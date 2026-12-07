<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `amazon_eventbridge/apis/events.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.put_events

- **Route**: `POST /#PutEvents`
- **Auth**: `sigv4`
- **Signature**: `def put_events(x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEventsErrorBody]`
- **Error**: `PutEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeEventsApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_events_api.py` |
| `PutEventsErrorBody` | `amazon_eventbridge/errors/put_events_error.py` |

