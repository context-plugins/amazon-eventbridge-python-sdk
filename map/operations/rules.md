<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_eventbridge/apis/rules.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.delete_rule

- **Route**: `POST /#DeleteRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_rule(x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRuleErrorBody]`
- **Error**: `DeleteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeRulesApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_rules_api.py` |
| `DeleteRuleErrorBody` | `amazon_eventbridge/errors/delete_rule_error.py` |

### client.rules.describe_rule

- **Route**: `POST /#DescribeRule`
- **Auth**: `sigv4`
- **Signature**: `def describe_rule(x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRuleErrorBody]`
- **Error**: `DescribeRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRuleOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_rule.py` |
| `DescribeRuleErrorBody` | `amazon_eventbridge/errors/describe_rule_error.py` |

### client.rules.disable_rule

- **Route**: `POST /#DisableRule`
- **Auth**: `sigv4`
- **Signature**: `def disable_rule(x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableRuleErrorBody]`
- **Error**: `DisableRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableRuleOrStr` | `amazon_eventbridge/models/enums/x_amz_target_disable_rule.py` |
| `DisableRuleErrorBody` | `amazon_eventbridge/errors/disable_rule_error.py` |

### client.rules.enable_rule

- **Route**: `POST /#EnableRule`
- **Auth**: `sigv4`
- **Signature**: `def enable_rule(x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableRuleErrorBody]`
- **Error**: `EnableRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableRuleOrStr` | `amazon_eventbridge/models/enums/x_amz_target_enable_rule.py` |
| `EnableRuleErrorBody` | `amazon_eventbridge/errors/enable_rule_error.py` |

### client.rules.list_rules

- **Route**: `POST /#ListRules`
- **Auth**: `sigv4`
- **Signature**: `def list_rules(x_amz_target: XAmzTargetListRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRulesErrorBody]`
- **Error**: `ListRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRulesOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_rules.py` |
| `ListRulesErrorBody` | `amazon_eventbridge/errors/list_rules_error.py` |

### client.rules.put_rule

- **Route**: `POST /#PutRule`
- **Auth**: `sigv4`
- **Signature**: `def put_rule(x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRuleErrorBody]`
- **Error**: `PutRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRuleOrStr` | `amazon_eventbridge/models/enums/x_amz_target_put_rule.py` |
| `PutRuleErrorBody` | `amazon_eventbridge/errors/put_rule_error.py` |

