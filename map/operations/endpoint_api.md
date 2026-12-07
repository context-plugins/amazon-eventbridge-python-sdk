<!-- Generated file — do not edit; regenerated with the SDK. -->

# EndpointApi — operations

Accessor: `client.endpoint_api` · Source: `amazon_eventbridge/apis/endpoint_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoint_api.create_endpoint

- **Route**: `POST /#CreateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def create_endpoint(x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEndpointErrorBody]`
- **Error**: `CreateEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEventBridgeEndpointApiOrStr` | `amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_endpoint_api.py` |
| `CreateEndpointErrorBody` | `amazon_eventbridge/errors/create_endpoint_error.py` |

### client.endpoint_api.delete_endpoint

- **Route**: `POST /#DeleteEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEndpointErrorBody]`
- **Error**: `DeleteEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEndpointOrStr` | `amazon_eventbridge/models/enums/x_amz_target_delete_endpoint.py` |
| `DeleteEndpointErrorBody` | `amazon_eventbridge/errors/delete_endpoint_error.py` |

### client.endpoint_api.describe_endpoint

- **Route**: `POST /#DescribeEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoint(x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEndpointErrorBody]`
- **Error**: `DescribeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointOrStr` | `amazon_eventbridge/models/enums/x_amz_target_describe_endpoint.py` |
| `DescribeEndpointErrorBody` | `amazon_eventbridge/errors/describe_endpoint_error.py` |

### client.endpoint_api.list_endpoints

- **Route**: `POST /#ListEndpoints`
- **Auth**: `sigv4`
- **Signature**: `def list_endpoints(x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEndpointsErrorBody]`
- **Error**: `ListEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEndpointsOrStr` | `amazon_eventbridge/models/enums/x_amz_target_list_endpoints.py` |
| `ListEndpointsErrorBody` | `amazon_eventbridge/errors/list_endpoints_error.py` |

### client.endpoint_api.update_endpoint

- **Route**: `POST /#UpdateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def update_endpoint(x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEndpointErrorBody]`
- **Error**: `UpdateEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEndpointOrStr` | `amazon_eventbridge/models/enums/x_amz_target_update_endpoint.py` |
| `UpdateEndpointErrorBody` | `amazon_eventbridge/errors/update_endpoint_error.py` |

