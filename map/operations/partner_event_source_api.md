<!-- Generated file — do not edit; regenerated with the SDK. -->

# PartnerEventSourceApi — operations

Accessor: `client.partner_event_source_api` · Source: `amazon_eventbridge/apis/partner_event_source_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.partner_event_source_api.create_partner_event_source

- **Route**: `POST /#CreatePartnerEventSource`
- **Auth**: `sigv4`
- **Signature**: `def create_partner_event_source(x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePartnerEventSourceErrorBody]`
- **Error**: `CreatePartnerEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_partner_event_source_api.py` |
| `CreatePartnerEventSourceErrorBody` | `amazon_eventbridge/errors/create_partner_event_source_error.py` |

### client.partner_event_source_api.delete_partner_event_source

- **Route**: `POST /#DeletePartnerEventSource`
- **Auth**: `sigv4`
- **Signature**: `def delete_partner_event_source(x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePartnerEventSourceErrorBody]`
- **Error**: `DeletePartnerEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePartnerEventSourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_partner_event_source.py` |
| `DeletePartnerEventSourceErrorBody` | `amazon_eventbridge/errors/delete_partner_event_source_error.py` |

### client.partner_event_source_api.describe_partner_event_source

- **Route**: `POST /#DescribePartnerEventSource`
- **Auth**: `sigv4`
- **Signature**: `def describe_partner_event_source(x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePartnerEventSourceErrorBody]`
- **Error**: `DescribePartnerEventSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePartnerEventSourceOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_partner_event_source.py` |
| `DescribePartnerEventSourceErrorBody` | `amazon_eventbridge/errors/describe_partner_event_source_error.py` |

### client.partner_event_source_api.list_partner_event_sources

- **Route**: `POST /#ListPartnerEventSources`
- **Auth**: `sigv4`
- **Signature**: `def list_partner_event_sources(x_amz_target: XAmzTargetListPartnerEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPartnerEventSourcesErrorBody]`
- **Error**: `ListPartnerEventSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPartnerEventSourcesOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_partner_event_sources.py` |
| `ListPartnerEventSourcesErrorBody` | `amazon_eventbridge/errors/list_partner_event_sources_error.py` |

