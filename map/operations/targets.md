<!-- Generated file — do not edit; regenerated with the SDK. -->

# Targets — operations

Accessor: `client.targets` · Source: `amazon_eventbridge/apis/targets.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.targets.list_targets_by_rule

- **Route**: `POST /#ListTargetsByRule`
- **Auth**: `sigv4`
- **Signature**: `def list_targets_by_rule(x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTargetsByRuleErrorBody]`
- **Error**: `ListTargetsByRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeTargetsApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_targets_api.py` |
| `ListTargetsByRuleErrorBody` | `amazon_eventbridge/errors/list_targets_by_rule_error.py` |

### client.targets.put_targets

- **Route**: `POST /#PutTargets`
- **Auth**: `sigv4`
- **Signature**: `def put_targets(x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutTargetsErrorBody]`
- **Error**: `PutTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutTargetsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_put_targets.py` |
| `PutTargetsErrorBody` | `amazon_eventbridge/errors/put_targets_error.py` |

### client.targets.remove_targets

- **Route**: `POST /#RemoveTargets`
- **Auth**: `sigv4`
- **Signature**: `def remove_targets(x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTargetsErrorBody]`
- **Error**: `RemoveTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTargetsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_remove_targets.py` |
| `RemoveTargetsErrorBody` | `amazon_eventbridge/errors/remove_targets_error.py` |

