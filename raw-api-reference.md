# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEventbridgeClient](amazon_eventbridge/client.py)

## ApiDestinationApi

> Source: [ApiDestinationApi](amazon_eventbridge/apis/api_destination_api.py)

<details>
<summary><code>def create_api_destination(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateApiDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. API destinations do not support private destinations, such as interface VPC endpoints. For more information, see API destinations in the EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_destination_api.with_raw_response.create_api_destination(
    XAmzTarget.AWS_EVENTS_CREATE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiDestinationErrorBody
```

**Async**

```python
result = await async_client.api_destination_api.with_raw_response.create_api_destination(
    XAmzTarget.AWS_EVENTS_CREATE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_eventbridge/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateApiDestinationErrorBody](amazon_eventbridge/errors/create_api_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateApiDestinationErrorBody](amazon_eventbridge/errors/create_api_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_api_destination(x_amz_target: XAmzTargetDeleteApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApiDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified API destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_destination_api.with_raw_response.delete_api_destination(
    XAmzTargetDeleteApiDestination.AWS_EVENTS_DELETE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiDestinationErrorBody
```

**Async**

```python
result = await async_client.api_destination_api.with_raw_response.delete_api_destination(
    XAmzTargetDeleteApiDestination.AWS_EVENTS_DELETE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApiDestinationOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_api_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteApiDestinationErrorBody](amazon_eventbridge/errors/delete_api_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApiDestinationErrorBody](amazon_eventbridge/errors/delete_api_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_api_destination(x_amz_target: XAmzTargetDescribeApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeApiDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an API destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_destination_api.with_raw_response.describe_api_destination(
    XAmzTargetDescribeApiDestination.AWS_EVENTS_DESCRIBE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApiDestinationErrorBody
```

**Async**

```python
result = await async_client.api_destination_api.with_raw_response.describe_api_destination(
    XAmzTargetDescribeApiDestination.AWS_EVENTS_DESCRIBE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeApiDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApiDestinationOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_api_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeApiDestinationErrorBody](amazon_eventbridge/errors/describe_api_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeApiDestinationErrorBody](amazon_eventbridge/errors/describe_api_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_api_destinations(x_amz_target: XAmzTargetListApiDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListApiDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of API destination in the account in the current Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_destination_api.with_raw_response.list_api_destinations(
    XAmzTargetListApiDestinations.AWS_EVENTS_LIST_API_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApiDestinationsErrorBody
```

**Async**

```python
result = await async_client.api_destination_api.with_raw_response.list_api_destinations(
    XAmzTargetListApiDestinations.AWS_EVENTS_LIST_API_DESTINATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApiDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApiDestinationsOrStr](amazon_eventbridge/models/enums/x_amz_target_list_api_destinations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListApiDestinationsErrorBody](amazon_eventbridge/errors/list_api_destinations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListApiDestinationsErrorBody](amazon_eventbridge/errors/list_api_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_api_destination(x_amz_target: XAmzTargetUpdateApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateApiDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an API destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_destination_api.with_raw_response.update_api_destination(
    XAmzTargetUpdateApiDestination.AWS_EVENTS_UPDATE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiDestinationErrorBody
```

**Async**

```python
result = await async_client.api_destination_api.with_raw_response.update_api_destination(
    XAmzTargetUpdateApiDestination.AWS_EVENTS_UPDATE_API_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApiDestinationOrStr](amazon_eventbridge/models/enums/x_amz_target_update_api_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UpdateApiDestinationErrorBody](amazon_eventbridge/errors/update_api_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateApiDestinationErrorBody](amazon_eventbridge/errors/update_api_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Archives

> Source: [Archives](amazon_eventbridge/apis/archives.py)

<details>
<summary><code>def create_archive(x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateArchiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an archive of events with the specified settings. When you create an archive, incoming events might not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you do not specify a pattern to filter events sent to the archive, all events are sent to the archive except replayed events. Replayed events are not sent to an archive. If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. For more information, see Encrypting archives in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archives.with_raw_response.create_archive(
    XAmzTargetAmazonEventBridgeArchivesApi.AWS_EVENTS_CREATE_ARCHIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveErrorBody
```

**Async**

```python
result = await async_client.archives.with_raw_response.create_archive(
    XAmzTargetAmazonEventBridgeArchivesApi.AWS_EVENTS_CREATE_ARCHIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateArchiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeArchivesApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_archives_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateArchiveErrorBody](amazon_eventbridge/errors/create_archive_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateArchiveErrorBody](amazon_eventbridge/errors/create_archive_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_archive(x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteArchiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified archive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archives.with_raw_response.delete_archive(XAmzTargetDeleteArchive.AWS_EVENTS_DELETE_ARCHIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveErrorBody
```

**Async**

```python
result = await async_client.archives.with_raw_response.delete_archive(XAmzTargetDeleteArchive.AWS_EVENTS_DELETE_ARCHIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteArchiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteArchiveOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_archive.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteArchiveErrorBody](amazon_eventbridge/errors/delete_archive_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteArchiveErrorBody](amazon_eventbridge/errors/delete_archive_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_archive(x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeArchiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an archive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archives.with_raw_response.describe_archive(XAmzTargetDescribeArchive.AWS_EVENTS_DESCRIBE_ARCHIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeArchiveErrorBody
```

**Async**

```python
result = await async_client.archives.with_raw_response.describe_archive(
    XAmzTargetDescribeArchive.AWS_EVENTS_DESCRIBE_ARCHIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeArchiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeArchiveOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_archive.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeArchiveErrorBody](amazon_eventbridge/errors/describe_archive_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeArchiveErrorBody](amazon_eventbridge/errors/describe_archive_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_archives(x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListArchivesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive names. Filter parameters are exclusive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archives.with_raw_response.list_archives(XAmzTargetListArchives.AWS_EVENTS_LIST_ARCHIVES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchivesErrorBody
```

**Async**

```python
result = await async_client.archives.with_raw_response.list_archives(XAmzTargetListArchives.AWS_EVENTS_LIST_ARCHIVES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArchivesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListArchivesOrStr](amazon_eventbridge/models/enums/x_amz_target_list_archives.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListArchivesErrorBody](amazon_eventbridge/errors/list_archives_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListArchivesErrorBody](amazon_eventbridge/errors/list_archives_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_archive(x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateArchiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified archive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.archives.with_raw_response.update_archive(XAmzTargetUpdateArchive.AWS_EVENTS_UPDATE_ARCHIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveErrorBody
```

**Async**

```python
result = await async_client.archives.with_raw_response.update_archive(XAmzTargetUpdateArchive.AWS_EVENTS_UPDATE_ARCHIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateArchiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateArchiveOrStr](amazon_eventbridge/models/enums/x_amz_target_update_archive.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UpdateArchiveErrorBody](amazon_eventbridge/errors/update_archive_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateArchiveErrorBody](amazon_eventbridge/errors/update_archive_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ConnectionApi

> Source: [ConnectionApi](amazon_eventbridge/apis/connection_api.py)

<details>
<summary><code>def create_connection(x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connection. A connection defines the authorization type and credentials to use for authorization with an API destination HTTP endpoint. For more information, see Connections for endpoint targets in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connection_api.with_raw_response.create_connection(
    XAmzTargetAmazonEventBridgeConnectionApi.AWS_EVENTS_CREATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

**Async**

```python
result = await async_client.connection_api.with_raw_response.create_connection(
    XAmzTargetAmazonEventBridgeConnectionApi.AWS_EVENTS_CREATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeConnectionApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_connection_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateConnectionErrorBody](amazon_eventbridge/errors/create_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateConnectionErrorBody](amazon_eventbridge/errors/create_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connection_api.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.AWS_EVENTS_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.connection_api.with_raw_response.delete_connection(
    XAmzTargetDeleteConnection.AWS_EVENTS_DELETE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConnectionOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteConnectionErrorBody](amazon_eventbridge/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](amazon_eventbridge/errors/delete_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_connection(x_amz_target: XAmzTargetDescribeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connection_api.with_raw_response.describe_connection(
    XAmzTargetDescribeConnection.AWS_EVENTS_DESCRIBE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionErrorBody
```

**Async**

```python
result = await async_client.connection_api.with_raw_response.describe_connection(
    XAmzTargetDescribeConnection.AWS_EVENTS_DESCRIBE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConnectionOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeConnectionErrorBody](amazon_eventbridge/errors/describe_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConnectionErrorBody](amazon_eventbridge/errors/describe_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connections(x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of connections from the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connection_api.with_raw_response.list_connections(XAmzTargetListConnections.AWS_EVENTS_LIST_CONNECTIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectionsErrorBody
```

**Async**

```python
result = await async_client.connection_api.with_raw_response.list_connections(
    XAmzTargetListConnections.AWS_EVENTS_LIST_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListConnectionsOrStr](amazon_eventbridge/models/enums/x_amz_target_list_connections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListConnectionsErrorBody](amazon_eventbridge/errors/list_connections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListConnectionsErrorBody](amazon_eventbridge/errors/list_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connection(x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates settings for a connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connection_api.with_raw_response.update_connection(
    XAmzTargetUpdateConnection.AWS_EVENTS_UPDATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

**Async**

```python
result = await async_client.connection_api.with_raw_response.update_connection(
    XAmzTargetUpdateConnection.AWS_EVENTS_UPDATE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateConnectionOrStr](amazon_eventbridge/models/enums/x_amz_target_update_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UpdateConnectionErrorBody](amazon_eventbridge/errors/update_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateConnectionErrorBody](amazon_eventbridge/errors/update_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EndpointApi

> Source: [EndpointApi](amazon_eventbridge/apis/endpoint_api.py)

<details>
<summary><code>def create_endpoint(x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a global endpoint. Global endpoints improve your application's availability by making it regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region. You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the health check reports a "healthy" state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint_api.with_raw_response.create_endpoint(
    XAmzTargetAmazonEventBridgeEndpointApi.AWS_EVENTS_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

**Async**

```python
result = await async_client.endpoint_api.with_raw_response.create_endpoint(
    XAmzTargetAmazonEventBridgeEndpointApi.AWS_EVENTS_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeEndpointApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_endpoint_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateEndpointErrorBody](amazon_eventbridge/errors/create_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEndpointErrorBody](amazon_eventbridge/errors/create_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing global endpoint. For more information about global endpoints, see Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint_api.with_raw_response.delete_endpoint(XAmzTargetDeleteEndpoint.AWS_EVENTS_DELETE_ENDPOINT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

**Async**

```python
result = await async_client.endpoint_api.with_raw_response.delete_endpoint(
    XAmzTargetDeleteEndpoint.AWS_EVENTS_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEndpointOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteEndpointErrorBody](amazon_eventbridge/errors/delete_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEndpointErrorBody](amazon_eventbridge/errors/delete_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoint(x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the information about an existing global endpoint. For more information about global endpoints, see Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint_api.with_raw_response.describe_endpoint(
    XAmzTargetDescribeEndpoint.AWS_EVENTS_DESCRIBE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

**Async**

```python
result = await async_client.endpoint_api.with_raw_response.describe_endpoint(
    XAmzTargetDescribeEndpoint.AWS_EVENTS_DESCRIBE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeEndpointErrorBody](amazon_eventbridge/errors/describe_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEndpointErrorBody](amazon_eventbridge/errors/describe_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_endpoints(x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the global endpoints associated with this account. For more information about global endpoints, see Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint_api.with_raw_response.list_endpoints(XAmzTargetListEndpoints.AWS_EVENTS_LIST_ENDPOINTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEndpointsErrorBody
```

**Async**

```python
result = await async_client.endpoint_api.with_raw_response.list_endpoints(
    XAmzTargetListEndpoints.AWS_EVENTS_LIST_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEndpointsOrStr](amazon_eventbridge/models/enums/x_amz_target_list_endpoints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListEndpointsErrorBody](amazon_eventbridge/errors/list_endpoints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEndpointsErrorBody](amazon_eventbridge/errors/list_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_endpoint(x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing endpoint. For more information about global endpoints, see Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint_api.with_raw_response.update_endpoint(XAmzTargetUpdateEndpoint.AWS_EVENTS_UPDATE_ENDPOINT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEndpointErrorBody
```

**Async**

```python
result = await async_client.endpoint_api.with_raw_response.update_endpoint(
    XAmzTargetUpdateEndpoint.AWS_EVENTS_UPDATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEndpointOrStr](amazon_eventbridge/models/enums/x_amz_target_update_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UpdateEndpointErrorBody](amazon_eventbridge/errors/update_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEndpointErrorBody](amazon_eventbridge/errors/update_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventBusApi

> Source: [EventBusApi](amazon_eventbridge/apis/event_bus_api.py)

<details>
<summary><code>def create_event_bus(x_amz_target: XAmzTargetAmazonEventBridgeEventBusApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventBusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new event bus within your account. This can be a custom event bus which you can use to receive events from your custom applications and services, or it can be a partner event bus which can be matched to a partner event source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_bus_api.with_raw_response.create_event_bus(
    XAmzTargetAmazonEventBridgeEventBusApi.AWS_EVENTS_CREATE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventBusErrorBody
```

**Async**

```python
result = await async_client.event_bus_api.with_raw_response.create_event_bus(
    XAmzTargetAmazonEventBridgeEventBusApi.AWS_EVENTS_CREATE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventBusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeEventBusApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_event_bus_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateEventBusErrorBody](amazon_eventbridge/errors/create_event_bus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventBusErrorBody](amazon_eventbridge/errors/create_event_bus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_bus(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventBusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to be deleted. You can't delete your account's default event bus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_bus_api.with_raw_response.delete_event_bus(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventBusErrorBody
```

**Async**

```python
result = await async_client.event_bus_api.with_raw_response.delete_event_bus(
    XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventBusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteEventBusErrorBody](amazon_eventbridge/errors/delete_event_bus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventBusErrorBody](amazon_eventbridge/errors/delete_event_bus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_bus(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventBusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays details about an event bus in your account. This can include the external Amazon Web Services accounts that are permitted to write events to your default event bus, and the associated policy. For custom event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your account to receive events from other accounts on its default event bus, use PutPermission. For more information about partner event buses, see CreateEventBus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_bus_api.with_raw_response.describe_event_bus(
    XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventBusErrorBody
```

**Async**

```python
result = await async_client.event_bus_api.with_raw_response.describe_event_bus(
    XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventBusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeEventBusErrorBody](amazon_eventbridge/errors/describe_event_bus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventBusErrorBody](amazon_eventbridge/errors/describe_event_bus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event_bus(x_amz_target: XAmzTargetUpdateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEventBusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified event bus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_bus_api.with_raw_response.update_event_bus(XAmzTargetUpdateEventBus.AWS_EVENTS_UPDATE_EVENT_BUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventBusErrorBody
```

**Async**

```python
result = await async_client.event_bus_api.with_raw_response.update_event_bus(
    XAmzTargetUpdateEventBus.AWS_EVENTS_UPDATE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventBusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_update_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UpdateEventBusErrorBody](amazon_eventbridge/errors/update_event_bus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEventBusErrorBody](amazon_eventbridge/errors/update_event_bus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventBuses

> Source: [EventBuses](amazon_eventbridge/apis/event_buses.py)

<details>
<summary><code>def create_event_bus2(x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventBus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new event bus within your account. This can be a custom event bus which you can use to receive events from your custom applications and services, or it can be a partner event bus which can be matched to a partner event source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_buses.with_raw_response.create_event_bus2(XAmzTargetCreateEventBus.AWS_EVENTS_CREATE_EVENT_BUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventBus2ErrorBody
```

**Async**

```python
result = await async_client.event_buses.with_raw_response.create_event_bus2(
    XAmzTargetCreateEventBus.AWS_EVENTS_CREATE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventBus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_create_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreateEventBus2ErrorBody](amazon_eventbridge/errors/create_event_bus2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventBus2ErrorBody](amazon_eventbridge/errors/create_event_bus2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_bus2(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventBus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to be deleted. You can't delete your account's default event bus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_buses.with_raw_response.delete_event_bus2(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventBus2ErrorBody
```

**Async**

```python
result = await async_client.event_buses.with_raw_response.delete_event_bus2(
    XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventBus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteEventBus2ErrorBody](amazon_eventbridge/errors/delete_event_bus2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventBus2ErrorBody](amazon_eventbridge/errors/delete_event_bus2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_bus2(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventBus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays details about an event bus in your account. This can include the external Amazon Web Services accounts that are permitted to write events to your default event bus, and the associated policy. For custom event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your account to receive events from other accounts on its default event bus, use PutPermission. For more information about partner event buses, see CreateEventBus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_buses.with_raw_response.describe_event_bus2(
    XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventBus2ErrorBody
```

**Async**

```python
result = await async_client.event_buses.with_raw_response.describe_event_bus2(
    XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventBus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventBusOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_event_bus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeEventBus2ErrorBody](amazon_eventbridge/errors/describe_event_bus2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventBus2ErrorBody](amazon_eventbridge/errors/describe_event_bus2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_buses(x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventBusesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the event buses in your account, including the default event bus, custom event buses, and partner event buses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_buses.with_raw_response.list_event_buses(
    XAmzTargetAmazonEventBridgeEventBusesApi.AWS_EVENTS_LIST_EVENT_BUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventBusesErrorBody
```

**Async**

```python
result = await async_client.event_buses.with_raw_response.list_event_buses(
    XAmzTargetAmazonEventBridgeEventBusesApi.AWS_EVENTS_LIST_EVENT_BUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventBusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeEventBusesApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_event_buses_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListEventBusesErrorBody](amazon_eventbridge/errors/list_event_buses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventBusesErrorBody](amazon_eventbridge/errors/list_event_buses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Events

> Source: [Events](amazon_eventbridge/apis/events.py)

<details>
<summary><code>def put_events(x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends custom events to Amazon EventBridge so that they can be matched to rules. You can batch multiple event entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate the entry size before you send the events. For more information, see Calculating PutEvents event entry size in the Amazon EventBridge User Guide . PutEvents accepts the data in JSON format. For the JSON number (integer) data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of 9,223,372,036,854,775,807. PutEvents will only process nested JSON up to 1000 levels deep.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.put_events(XAmzTargetAmazonEventBridgeEventsApi.AWS_EVENTS_PUT_EVENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventsErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.put_events(
    XAmzTargetAmazonEventBridgeEventsApi.AWS_EVENTS_PUT_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeEventsApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_events_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [PutEventsErrorBody](amazon_eventbridge/errors/put_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEventsErrorBody](amazon_eventbridge/errors/put_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_eventbridge/apis/operations.py)

<details>
<summary><code>def activate_event_source(x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ActivateEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates a partner event source that has been deactivated. Once activated, your matching event bus will start receiving events from the event source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.activate_event_source(
    XAmzTargetAmazonEventBridgeOperationsApi.AWS_EVENTS_ACTIVATE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateEventSourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.activate_event_source(
    XAmzTargetAmazonEventBridgeOperationsApi.AWS_EVENTS_ACTIVATE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeOperationsApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ActivateEventSourceErrorBody](amazon_eventbridge/errors/activate_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ActivateEventSourceErrorBody](amazon_eventbridge/errors/activate_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_event_source(x_amz_target: XAmzTargetDeactivateEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeactivateEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use this operation to temporarily stop receiving events from the specified partner event source. The matching event bus is not deleted. When you deactivate a partner event source, the source goes into PENDING state. If it remains in PENDING state for more than two weeks, it is deleted. To activate a deactivated partner event source, use ActivateEventSource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deactivate_event_source(
    XAmzTargetDeactivateEventSource.AWS_EVENTS_DEACTIVATE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateEventSourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deactivate_event_source(
    XAmzTargetDeactivateEventSource.AWS_EVENTS_DEACTIVATE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeactivateEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeactivateEventSourceOrStr](amazon_eventbridge/models/enums/x_amz_target_deactivate_event_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeactivateEventSourceErrorBody](amazon_eventbridge/errors/deactivate_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeactivateEventSourceErrorBody](amazon_eventbridge/errors/deactivate_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deauthorize_connection(x_amz_target: XAmzTargetDeauthorizeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeauthorizeConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes all authorization parameters from the connection. This lets you remove the secret from the connection so you can reuse it without having to create a new connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deauthorize_connection(
    XAmzTargetDeauthorizeConnection.AWS_EVENTS_DEAUTHORIZE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeauthorizeConnectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deauthorize_connection(
    XAmzTargetDeauthorizeConnection.AWS_EVENTS_DEAUTHORIZE_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeauthorizeConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeauthorizeConnectionOrStr](amazon_eventbridge/models/enums/x_amz_target_deauthorize_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeauthorizeConnectionErrorBody](amazon_eventbridge/errors/deauthorize_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeauthorizeConnectionErrorBody](amazon_eventbridge/errors/deauthorize_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_source(x_amz_target: XAmzTargetDescribeEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists details about a partner event source that is shared with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_event_source(
    XAmzTargetDescribeEventSource.AWS_EVENTS_DESCRIBE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_event_source(
    XAmzTargetDescribeEventSource.AWS_EVENTS_DESCRIBE_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventSourceOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_event_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeEventSourceErrorBody](amazon_eventbridge/errors/describe_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventSourceErrorBody](amazon_eventbridge/errors/describe_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_sources(x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use this to see all the partner event sources that have been shared with your Amazon Web Services account. For more information about partner event sources, see CreateEventBus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_event_sources(
    XAmzTargetListEventSources.AWS_EVENTS_LIST_EVENT_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventSourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_event_sources(
    XAmzTargetListEventSources.AWS_EVENTS_LIST_EVENT_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEventSourcesOrStr](amazon_eventbridge/models/enums/x_amz_target_list_event_sources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListEventSourcesErrorBody](amazon_eventbridge/errors/list_event_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventSourcesErrorBody](amazon_eventbridge/errors/list_event_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_partner_event_source_accounts(x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPartnerEventSourceAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular partner event source name is associated with. This operation is not used by Amazon Web Services customers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_partner_event_source_accounts(
    XAmzTargetListPartnerEventSourceAccounts.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnerEventSourceAccountsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_partner_event_source_accounts(
    XAmzTargetListPartnerEventSourceAccounts.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCE_ACCOUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnerEventSourceAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPartnerEventSourceAccountsOrStr](amazon_eventbridge/models/enums/x_amz_target_list_partner_event_source_accounts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListPartnerEventSourceAccountsErrorBody](amazon_eventbridge/errors/list_partner_event_source_accounts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPartnerEventSourceAccountsErrorBody](amazon_eventbridge/errors/list_partner_event_source_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rule_names_by_target(x_amz_target: XAmzTargetListRuleNamesByTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRuleNamesByTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a specific target in your account. The maximum number of results per page for requests is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_rule_names_by_target(
    XAmzTargetListRuleNamesByTarget.AWS_EVENTS_LIST_RULE_NAMES_BY_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRuleNamesByTargetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_rule_names_by_target(
    XAmzTargetListRuleNamesByTarget.AWS_EVENTS_LIST_RULE_NAMES_BY_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRuleNamesByTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRuleNamesByTargetOrStr](amazon_eventbridge/models/enums/x_amz_target_list_rule_names_by_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListRuleNamesByTargetErrorBody](amazon_eventbridge/errors/list_rule_names_by_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRuleNamesByTargetErrorBody](amazon_eventbridge/errors/list_rule_names_by_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be tagged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_EVENTS_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_EVENTS_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_eventbridge/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_eventbridge/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_eventbridge/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_partner_events(x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutPartnerEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services customers do not use this operation. For information on calculating event batch size, see Calculating EventBridge PutEvents event entry size in the EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_partner_events(
    XAmzTargetPutPartnerEvents.AWS_EVENTS_PUT_PARTNER_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPartnerEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_partner_events(
    XAmzTargetPutPartnerEvents.AWS_EVENTS_PUT_PARTNER_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPartnerEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPartnerEventsOrStr](amazon_eventbridge/models/enums/x_amz_target_put_partner_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [PutPartnerEventsErrorBody](amazon_eventbridge/errors/put_partner_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutPartnerEventsErrorBody](amazon_eventbridge/errors/put_partner_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_permission(x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutPermissionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Running PutPermission permits the specified Amazon Web Services account or Amazon Web Services organization to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events arriving to an event bus in your account. For another account to send events to your account, that external account must have an EventBridge rule with your account's event bus as a target. To enable multiple Amazon Web Services accounts to put events to your event bus, run PutPermission once for each of these accounts. Or, if all the accounts are members of the same Amazon Web Services organization, you can run PutPermission once specifying Principal as "*" and specifying the Amazon Web Services organization ID in Condition, to grant permissions to all accounts in that organization. If you grant permissions using an organization, then accounts in that organization must specify a RoleArn with proper permissions when they use PutTarget to add your account's event bus as a target. For more information, see Sending and Receiving Events Between Amazon Web Services Accounts in the Amazon EventBridge User Guide. The permission policy on the event bus cannot exceed 10 KB i

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_permission(XAmzTargetPutPermission.AWS_EVENTS_PUT_PERMISSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPermissionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_permission(
    XAmzTargetPutPermission.AWS_EVENTS_PUT_PERMISSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPermissionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPermissionOrStr](amazon_eventbridge/models/enums/x_amz_target_put_permission.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [PutPermissionErrorBody](amazon_eventbridge/errors/put_permission_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutPermissionErrorBody](amazon_eventbridge/errors/put_permission_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_permission(x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemovePermissionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes the permission of another Amazon Web Services account to be able to put events to the specified event bus. Specify the account to revoke by the StatementId value that you associated with the account when you granted it permission with PutPermission. You can find the StatementId by using DescribeEventBus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_permission(XAmzTargetRemovePermission.AWS_EVENTS_REMOVE_PERMISSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePermissionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_permission(
    XAmzTargetRemovePermission.AWS_EVENTS_REMOVE_PERMISSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePermissionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemovePermissionOrStr](amazon_eventbridge/models/enums/x_amz_target_remove_permission.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [RemovePermissionErrorBody](amazon_eventbridge/errors/remove_permission_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemovePermissionErrorBody](amazon_eventbridge/errors/remove_permission_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.AWS_EVENTS_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.AWS_EVENTS_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_eventbridge/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [TagResourceErrorBody](amazon_eventbridge/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_eventbridge/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_event_pattern(x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestEventPatternErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests whether the specified event pattern matches the provided event. Most services in Amazon Web Services treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they match the ARN syntax in the event you want to match.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.test_event_pattern(
    XAmzTargetTestEventPattern.AWS_EVENTS_TEST_EVENT_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestEventPatternErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.test_event_pattern(
    XAmzTargetTestEventPattern.AWS_EVENTS_TEST_EVENT_PATTERN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestEventPatternErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestEventPatternOrStr](amazon_eventbridge/models/enums/x_amz_target_test_event_pattern.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [TestEventPatternErrorBody](amazon_eventbridge/errors/test_event_pattern_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestEventPatternErrorBody](amazon_eventbridge/errors/test_event_pattern_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event buses can be tagged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.AWS_EVENTS_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_EVENTS_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_eventbridge/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_eventbridge/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_eventbridge/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PartnerEventSourceApi

> Source: [PartnerEventSourceApi](amazon_eventbridge/apis/partner_event_source_api.py)

<details>
<summary><code>def create_partner_event_source(x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePartnerEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services customers. Each partner event source can be used by one Amazon Web Services account to create a matching partner event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each Amazon Web Services account that wants to receive those event types. A partner event source creates events based on resources within the SaaS partner's service or application. An Amazon Web Services account that creates a partner event bus that matches the partner event source can use that event bus to receive events from the partner, and then process them using Amazon Web Services Events rules and targets. Partner event source names follow this format: partner_name/event_namespace/event_name partner_name is determined during partner registration, and identifies the partner to Amazon Web Services customers. event_namespace is determined by the partner, and is a way for the partner to categorize their events. event_name is determined by the partner, and should uniquely identify an event-generating resource within the partner system. The event_name must be un

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partner_event_source_api.with_raw_response.create_partner_event_source(
    XAmzTargetAmazonEventBridgePartnerEventSourceApi.AWS_EVENTS_CREATE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnerEventSourceErrorBody
```

**Async**

```python
result = await async_client.partner_event_source_api.with_raw_response.create_partner_event_source(
    XAmzTargetAmazonEventBridgePartnerEventSourceApi.AWS_EVENTS_CREATE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnerEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_partner_event_source_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CreatePartnerEventSourceErrorBody](amazon_eventbridge/errors/create_partner_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePartnerEventSourceErrorBody](amazon_eventbridge/errors/create_partner_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_partner_event_source(x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePartnerEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is used by SaaS partners to delete a partner event source. This operation is not used by Amazon Web Services customers. When you delete an event source, the status of the corresponding partner event bus in the Amazon Web Services customer account becomes DELETED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partner_event_source_api.with_raw_response.delete_partner_event_source(
    XAmzTargetDeletePartnerEventSource.AWS_EVENTS_DELETE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnerEventSourceErrorBody
```

**Async**

```python
result = await async_client.partner_event_source_api.with_raw_response.delete_partner_event_source(
    XAmzTargetDeletePartnerEventSource.AWS_EVENTS_DELETE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnerEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePartnerEventSourceOrStr](amazon_eventbridge/models/enums/x_amz_target_delete_partner_event_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeletePartnerEventSourceErrorBody](amazon_eventbridge/errors/delete_partner_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePartnerEventSourceErrorBody](amazon_eventbridge/errors/delete_partner_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_partner_event_source(x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePartnerEventSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An SaaS partner can use this operation to list details about a partner event source that they have created. Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use DescribeEventSource to see details about a partner event source that is shared with them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partner_event_source_api.with_raw_response.describe_partner_event_source(
    XAmzTargetDescribePartnerEventSource.AWS_EVENTS_DESCRIBE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePartnerEventSourceErrorBody
```

**Async**

```python
result = await async_client.partner_event_source_api.with_raw_response.describe_partner_event_source(
    XAmzTargetDescribePartnerEventSource.AWS_EVENTS_DESCRIBE_PARTNER_EVENT_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePartnerEventSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePartnerEventSourceOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_partner_event_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribePartnerEventSourceErrorBody](amazon_eventbridge/errors/describe_partner_event_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePartnerEventSourceErrorBody](amazon_eventbridge/errors/describe_partner_event_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_partner_event_sources(x_amz_target: XAmzTargetListPartnerEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPartnerEventSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An SaaS partner can use this operation to list all the partner event source names that they have created. This operation is not used by Amazon Web Services customers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partner_event_source_api.with_raw_response.list_partner_event_sources(
    XAmzTargetListPartnerEventSources.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnerEventSourcesErrorBody
```

**Async**

```python
result = await async_client.partner_event_source_api.with_raw_response.list_partner_event_sources(
    XAmzTargetListPartnerEventSources.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnerEventSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPartnerEventSourcesOrStr](amazon_eventbridge/models/enums/x_amz_target_list_partner_event_sources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListPartnerEventSourcesErrorBody](amazon_eventbridge/errors/list_partner_event_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPartnerEventSourcesErrorBody](amazon_eventbridge/errors/list_partner_event_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplayApi

> Source: [ReplayApi](amazon_eventbridge/apis/replay_api.py)

<details>
<summary><code>def cancel_replay(x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelReplayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the specified replay.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replay_api.with_raw_response.cancel_replay(
    XAmzTargetAmazonEventBridgeReplayApi.AWS_EVENTS_CANCEL_REPLAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelReplayErrorBody
```

**Async**

```python
result = await async_client.replay_api.with_raw_response.cancel_replay(
    XAmzTargetAmazonEventBridgeReplayApi.AWS_EVENTS_CANCEL_REPLAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelReplayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeReplayApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_replay_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [CancelReplayErrorBody](amazon_eventbridge/errors/cancel_replay_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelReplayErrorBody](amazon_eventbridge/errors/cancel_replay_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replay(x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a replay. Use DescribeReplay to determine the progress of a running replay. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use StartReplay and specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for EventLastReplayedTime indicates the time within the specified time range associated with the last event replayed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replay_api.with_raw_response.describe_replay(XAmzTargetDescribeReplay.AWS_EVENTS_DESCRIBE_REPLAY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplayErrorBody
```

**Async**

```python
result = await async_client.replay_api.with_raw_response.describe_replay(
    XAmzTargetDescribeReplay.AWS_EVENTS_DESCRIBE_REPLAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplayOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_replay.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeReplayErrorBody](amazon_eventbridge/errors/describe_replay_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplayErrorBody](amazon_eventbridge/errors/describe_replay_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_replays(x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReplaysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay names. Filter parameters are exclusive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replay_api.with_raw_response.list_replays(XAmzTargetListReplays.AWS_EVENTS_LIST_REPLAYS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReplaysErrorBody
```

**Async**

```python
result = await async_client.replay_api.with_raw_response.list_replays(XAmzTargetListReplays.AWS_EVENTS_LIST_REPLAYS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReplaysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReplaysOrStr](amazon_eventbridge/models/enums/x_amz_target_list_replays.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListReplaysErrorBody](amazon_eventbridge/errors/list_replays_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReplaysErrorBody](amazon_eventbridge/errors/list_replays_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replay(x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added to the archive. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for EventLastReplayedTime indicates the time within the specified time range associated with the last event replayed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replay_api.with_raw_response.start_replay(XAmzTargetStartReplay.AWS_EVENTS_START_REPLAY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplayErrorBody
```

**Async**

```python
result = await async_client.replay_api.with_raw_response.start_replay(XAmzTargetStartReplay.AWS_EVENTS_START_REPLAY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplayOrStr](amazon_eventbridge/models/enums/x_amz_target_start_replay.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [StartReplayErrorBody](amazon_eventbridge/errors/start_replay_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplayErrorBody](amazon_eventbridge/errors/start_replay_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rules

> Source: [Rules](amazon_eventbridge/apis/rules.py)

<details>
<summary><code>def delete_rule(x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified rule. Before you can delete the rule, you must remove all targets, using RemoveTargets. When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of time for changes to take effect. If you call delete rule multiple times for the same rule, all calls will succeed. When you call delete rule for a non-existent custom eventbus, ResourceNotFoundException is returned. Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules are created by those other Amazon Web Services services to support functionality in those services. You can delete these rules using the Force option, but you should do so only if you are sure the other service is not still using that rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.delete_rule(XAmzTargetAmazonEventBridgeRulesApi.AWS_EVENTS_DELETE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.delete_rule(
    XAmzTargetAmazonEventBridgeRulesApi.AWS_EVENTS_DELETE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeRulesApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_rules_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DeleteRuleErrorBody](amazon_eventbridge/errors/delete_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRuleErrorBody](amazon_eventbridge/errors/delete_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rule(x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified rule. DescribeRule does not list the targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.describe_rule(XAmzTargetDescribeRule.AWS_EVENTS_DESCRIBE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.describe_rule(XAmzTargetDescribeRule.AWS_EVENTS_DESCRIBE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRuleOrStr](amazon_eventbridge/models/enums/x_amz_target_describe_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DescribeRuleErrorBody](amazon_eventbridge/errors/describe_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRuleErrorBody](amazon_eventbridge/errors/describe_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_rule(x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a schedule expression. When you disable a rule, incoming events might continue to match to the disabled rule. Allow a short period of time for changes to take effect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.disable_rule(XAmzTargetDisableRule.AWS_EVENTS_DISABLE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.disable_rule(XAmzTargetDisableRule.AWS_EVENTS_DISABLE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableRuleOrStr](amazon_eventbridge/models/enums/x_amz_target_disable_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [DisableRuleErrorBody](amazon_eventbridge/errors/disable_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableRuleErrorBody](amazon_eventbridge/errors/disable_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_rule(x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the specified rule. If the rule does not exist, the operation fails. When you enable a rule, incoming events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to take effect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.enable_rule(XAmzTargetEnableRule.AWS_EVENTS_ENABLE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.enable_rule(XAmzTargetEnableRule.AWS_EVENTS_ENABLE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableRuleOrStr](amazon_eventbridge/models/enums/x_amz_target_enable_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [EnableRuleErrorBody](amazon_eventbridge/errors/enable_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableRuleErrorBody](amazon_eventbridge/errors/enable_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rules(x_amz_target: XAmzTargetListRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match to the rule names. The maximum number of results per page for requests is 100. ListRules does not list the targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.list_rules(XAmzTargetListRules.AWS_EVENTS_LIST_RULES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.list_rules(XAmzTargetListRules.AWS_EVENTS_LIST_RULES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRulesOrStr](amazon_eventbridge/models/enums/x_amz_target_list_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListRulesErrorBody](amazon_eventbridge/errors/list_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRulesErrorBody](amazon_eventbridge/errors/list_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_rule(x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can disable a rule using DisableRule. A single rule watches for events from a single event bus. Events generated by Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services or applications go to the matching partner event bus. If you have custom applications or services, you can specify whether their events go to your default event bus or a custom event bus that you have created. For more information, see CreateEventBus. If you are updating an existing rule, the rule is replaced with what you specify in this PutRule command. If you omit arguments in PutRule, the old values for those arguments are not kept. Instead, they are replaced with null values. When you create or update a rule, incoming events might not immediately start matching to new or updated rules. Allow a short period of time for changes to take effect. A rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.put_rule(XAmzTargetPutRule.AWS_EVENTS_PUT_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.put_rule(XAmzTargetPutRule.AWS_EVENTS_PUT_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRuleOrStr](amazon_eventbridge/models/enums/x_amz_target_put_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [PutRuleErrorBody](amazon_eventbridge/errors/put_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRuleErrorBody](amazon_eventbridge/errors/put_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Targets

> Source: [Targets](amazon_eventbridge/apis/targets.py)

<details>
<summary><code>def list_targets_by_rule(x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTargetsByRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the targets assigned to the specified rule. The maximum number of results per page for requests is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.list_targets_by_rule(
    XAmzTargetAmazonEventBridgeTargetsApi.AWS_EVENTS_LIST_TARGETS_BY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsByRuleErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.list_targets_by_rule(
    XAmzTargetAmazonEventBridgeTargetsApi.AWS_EVENTS_LIST_TARGETS_BY_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsByRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEventBridgeTargetsApiOrStr](amazon_eventbridge/models/enums/x_amz_target_amazon_event_bridge_targets_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [ListTargetsByRuleErrorBody](amazon_eventbridge/errors/list_targets_by_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTargetsByRuleErrorBody](amazon_eventbridge/errors/list_targets_by_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_targets(x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified targets to the specified rule, or updates the targets if they are already associated with the rule. Targets are the resources that are invoked when a rule is triggered. The maximum number of entries per request is 10. Each rule can have up to five (5) targets associated with it at one time. For a list of services you can configure as targets for events, see EventBridge targets in the Amazon EventBridge User Guide . Creating rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in targets are: Amazon EBS CreateSnapshot API call Amazon EC2 RebootInstances API call Amazon EC2 StopInstances API call Amazon EC2 TerminateInstances API call For some target types, PutTargets provides target-specific parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by using the KinesisParameters argument. To invoke a command on multiple EC2 instances with one rule, you can use the RunCommandParameters field. To be able to make API calls against the resources that you own, Amazon EventBridge needs the appropriate permissions: For Lambda and Amazon SNS resources, EventBridge relies o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.put_targets(XAmzTargetPutTargets.AWS_EVENTS_PUT_TARGETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTargetsErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.put_targets(XAmzTargetPutTargets.AWS_EVENTS_PUT_TARGETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutTargetsOrStr](amazon_eventbridge/models/enums/x_amz_target_put_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [PutTargetsErrorBody](amazon_eventbridge/errors/put_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutTargetsErrorBody](amazon_eventbridge/errors/put_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_targets(x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified targets from the specified rule. When the rule is triggered, those targets are no longer be invoked. A successful execution of RemoveTargets doesn't guarantee all targets are removed from the rule, it means that the target(s) listed in the request are removed. When you remove a target, when the associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes to take effect. This action can partially fail if too many requests are made at the same time. If that happens, FailedEntryCount is non-zero in the response and each entry in FailedEntries provides the ID of the failed target and the error code. The maximum number of entries per request is 10.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.remove_targets(XAmzTargetRemoveTargets.AWS_EVENTS_REMOVE_TARGETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTargetsErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.remove_targets(XAmzTargetRemoveTargets.AWS_EVENTS_REMOVE_TARGETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTargetsOrStr](amazon_eventbridge/models/enums/x_amz_target_remove_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge/core/results.py)&#91;None, [RemoveTargetsErrorBody](amazon_eventbridge/errors/remove_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTargetsErrorBody](amazon_eventbridge/errors/remove_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_eventbridge/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

