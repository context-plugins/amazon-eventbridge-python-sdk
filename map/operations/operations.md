<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_eventbridge/apis/operations.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.activate_event_source

- **Route**: `POST /#ActivateEventSource`
- **Auth**: `sigv4`
- **Signature**: `def activate_event_source(x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivateEventSourceErrorBody]`
- **Error**: `ActivateEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeOperationsApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_operations_api.py` |
| `ActivateEventSourceErrorBody` | `amazon_eventbridge/errors/activate_event_source_error.py` |

### client.operations.deactivate_event_source

- **Route**: `POST /#DeactivateEventSource`
- **Auth**: `sigv4`
- **Signature**: `def deactivate_event_source(x_amz_target: XAmzTargetDeactivateEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivateEventSourceErrorBody]`
- **Error**: `DeactivateEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeactivateEventSourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_deactivate_event_source.py` |
| `DeactivateEventSourceErrorBody` | `amazon_eventbridge/errors/deactivate_event_source_error.py` |

### client.operations.deauthorize_connection

- **Route**: `POST /#DeauthorizeConnection`
- **Auth**: `sigv4`
- **Signature**: `def deauthorize_connection(x_amz_target: XAmzTargetDeauthorizeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeauthorizeConnectionErrorBody]`
- **Error**: `DeauthorizeConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeauthorizeConnectionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_deauthorize_connection.py` |
| `DeauthorizeConnectionErrorBody` | `amazon_eventbridge/errors/deauthorize_connection_error.py` |

### client.operations.describe_event_source

- **Route**: `POST /#DescribeEventSource`
- **Auth**: `sigv4`
- **Signature**: `def describe_event_source(x_amz_target: XAmzTargetDescribeEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventSourceErrorBody]`
- **Error**: `DescribeEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventSourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_event_source.py` |
| `DescribeEventSourceErrorBody` | `amazon_eventbridge/errors/describe_event_source_error.py` |

### client.operations.list_event_sources

- **Route**: `POST /#ListEventSources`
- **Auth**: `sigv4`
- **Signature**: `def list_event_sources(x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventSourcesErrorBody]`
- **Error**: `ListEventSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEventSourcesOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_event_sources.py` |
| `ListEventSourcesErrorBody` | `amazon_eventbridge/errors/list_event_sources_error.py` |

### client.operations.list_partner_event_source_accounts

- **Route**: `POST /#ListPartnerEventSourceAccounts`
- **Auth**: `sigv4`
- **Signature**: `def list_partner_event_source_accounts(x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPartnerEventSourceAccountsErrorBody]`
- **Error**: `ListPartnerEventSourceAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPartnerEventSourceAccountsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_partner_event_source_accounts.py` |
| `ListPartnerEventSourceAccountsErrorBody` | `amazon_eventbridge/errors/list_partner_event_source_accounts_error.py` |

### client.operations.list_rule_names_by_target

- **Route**: `POST /#ListRuleNamesByTarget`
- **Auth**: `sigv4`
- **Signature**: `def list_rule_names_by_target(x_amz_target: XAmzTargetListRuleNamesByTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRuleNamesByTargetErrorBody]`
- **Error**: `ListRuleNamesByTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRuleNamesByTargetOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_rule_names_by_target.py` |
| `ListRuleNamesByTargetErrorBody` | `amazon_eventbridge/errors/list_rule_names_by_target_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_eventbridge/errors/list_tags_for_resource_error.py` |

### client.operations.put_partner_events

- **Route**: `POST /#PutPartnerEvents`
- **Auth**: `sigv4`
- **Signature**: `def put_partner_events(x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPartnerEventsErrorBody]`
- **Error**: `PutPartnerEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPartnerEventsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_put_partner_events.py` |
| `PutPartnerEventsErrorBody` | `amazon_eventbridge/errors/put_partner_events_error.py` |

### client.operations.put_permission

- **Route**: `POST /#PutPermission`
- **Auth**: `sigv4`
- **Signature**: `def put_permission(x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPermissionErrorBody]`
- **Error**: `PutPermissionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPermissionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_put_permission.py` |
| `PutPermissionErrorBody` | `amazon_eventbridge/errors/put_permission_error.py` |

### client.operations.remove_permission

- **Route**: `POST /#RemovePermission`
- **Auth**: `sigv4`
- **Signature**: `def remove_permission(x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemovePermissionErrorBody]`
- **Error**: `RemovePermissionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemovePermissionOrStr` | `amazon_eventbridge/models/enums/x_amz_target_remove_permission.py` |
| `RemovePermissionErrorBody` | `amazon_eventbridge/errors/remove_permission_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_eventbridge/errors/tag_resource_error.py` |

### client.operations.test_event_pattern

- **Route**: `POST /#TestEventPattern`
- **Auth**: `sigv4`
- **Signature**: `def test_event_pattern(x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestEventPatternErrorBody]`
- **Error**: `TestEventPatternErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestEventPatternOrStr` | `amazon_eventbridge/models/enums/x_amz_target_test_event_pattern.py` |
| `TestEventPatternErrorBody` | `amazon_eventbridge/errors/test_event_pattern_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_eventbridge/errors/untag_resource_error.py` |

