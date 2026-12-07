<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplayApi — operations

Accessor: `client.replay_api` · Source: `amazon_eventbridge/apis/replay_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replay_api.cancel_replay

- **Route**: `POST /#CancelReplay`
- **Auth**: `sigv4`
- **Signature**: `def cancel_replay(x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelReplayErrorBody]`
- **Error**: `CancelReplayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeReplayApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_replay_api.py` |
| `CancelReplayErrorBody` | `amazon_eventbridge/errors/cancel_replay_error.py` |

### client.replay_api.describe_replay

- **Route**: `POST /#DescribeReplay`
- **Auth**: `sigv4`
- **Signature**: `def describe_replay(x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplayErrorBody]`
- **Error**: `DescribeReplayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplayOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_replay.py` |
| `DescribeReplayErrorBody` | `amazon_eventbridge/errors/describe_replay_error.py` |

### client.replay_api.list_replays

- **Route**: `POST /#ListReplays`
- **Auth**: `sigv4`
- **Signature**: `def list_replays(x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReplaysErrorBody]`
- **Error**: `ListReplaysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReplaysOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_replays.py` |
| `ListReplaysErrorBody` | `amazon_eventbridge/errors/list_replays_error.py` |

### client.replay_api.start_replay

- **Route**: `POST /#StartReplay`
- **Auth**: `sigv4`
- **Signature**: `def start_replay(x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplayErrorBody]`
- **Error**: `StartReplayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplayOrStr` | `amazon_eventbridge/models/enums/x_amz_target_start_replay.py` |
| `StartReplayErrorBody` | `amazon_eventbridge/errors/start_replay_error.py` |

