# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonEventbridgeClient](amazon_eventbridge/client.py)

## ApiDestinationApi

> Source: [ApiDestinationApi](amazon_eventbridge/apis/api_destination_api.py)

<details>
<summary><code>def create_api_destination(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.api_destination_api.create_api_destination(XAmzTarget.AWS_EVENTS_CREATE_API_DESTINATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApiDestinationErrorBody
```

**Async**

```python
try:
    await async_client.api_destination_api.create_api_destination(XAmzTarget.AWS_EVENTS_CREATE_API_DESTINATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApiDestinationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateApiDestinationErrorBody](amazon_eventbridge/errors/create_api_destination_error.py)&#93;</code>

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
<summary><code>def delete_api_destination(x_amz_target: XAmzTargetDeleteApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.api_destination_api.delete_api_destination(XAmzTargetDeleteApiDestination.AWS_EVENTS_DELETE_API_DESTINATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApiDestinationErrorBody
```

**Async**

```python
try:
    await async_client.api_destination_api.delete_api_destination(
        XAmzTargetDeleteApiDestination.AWS_EVENTS_DELETE_API_DESTINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApiDestinationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteApiDestinationErrorBody](amazon_eventbridge/errors/delete_api_destination_error.py)&#93;</code>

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
<summary><code>def describe_api_destination(x_amz_target: XAmzTargetDescribeApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.api_destination_api.describe_api_destination(
        XAmzTargetDescribeApiDestination.AWS_EVENTS_DESCRIBE_API_DESTINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApiDestinationErrorBody
```

**Async**

```python
try:
    await async_client.api_destination_api.describe_api_destination(
        XAmzTargetDescribeApiDestination.AWS_EVENTS_DESCRIBE_API_DESTINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApiDestinationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeApiDestinationErrorBody](amazon_eventbridge/errors/describe_api_destination_error.py)&#93;</code>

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
<summary><code>def list_api_destinations(x_amz_target: XAmzTargetListApiDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.api_destination_api.list_api_destinations(XAmzTargetListApiDestinations.AWS_EVENTS_LIST_API_DESTINATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApiDestinationsErrorBody
```

**Async**

```python
try:
    await async_client.api_destination_api.list_api_destinations(
        XAmzTargetListApiDestinations.AWS_EVENTS_LIST_API_DESTINATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApiDestinationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListApiDestinationsErrorBody](amazon_eventbridge/errors/list_api_destinations_error.py)&#93;</code>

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
<summary><code>def update_api_destination(x_amz_target: XAmzTargetUpdateApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.api_destination_api.update_api_destination(XAmzTargetUpdateApiDestination.AWS_EVENTS_UPDATE_API_DESTINATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApiDestinationErrorBody
```

**Async**

```python
try:
    await async_client.api_destination_api.update_api_destination(
        XAmzTargetUpdateApiDestination.AWS_EVENTS_UPDATE_API_DESTINATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApiDestinationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UpdateApiDestinationErrorBody](amazon_eventbridge/errors/update_api_destination_error.py)&#93;</code>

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
<summary><code>def create_archive(x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.archives.create_archive(XAmzTargetAmazonEventBridgeArchivesApi.AWS_EVENTS_CREATE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveErrorBody
```

**Async**

```python
try:
    await async_client.archives.create_archive(XAmzTargetAmazonEventBridgeArchivesApi.AWS_EVENTS_CREATE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateArchiveErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateArchiveErrorBody](amazon_eventbridge/errors/create_archive_error.py)&#93;</code>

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
<summary><code>def delete_archive(x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.archives.delete_archive(XAmzTargetDeleteArchive.AWS_EVENTS_DELETE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveErrorBody
```

**Async**

```python
try:
    await async_client.archives.delete_archive(XAmzTargetDeleteArchive.AWS_EVENTS_DELETE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteArchiveErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteArchiveErrorBody](amazon_eventbridge/errors/delete_archive_error.py)&#93;</code>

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
<summary><code>def describe_archive(x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.archives.describe_archive(XAmzTargetDescribeArchive.AWS_EVENTS_DESCRIBE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeArchiveErrorBody
```

**Async**

```python
try:
    await async_client.archives.describe_archive(XAmzTargetDescribeArchive.AWS_EVENTS_DESCRIBE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeArchiveErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeArchiveErrorBody](amazon_eventbridge/errors/describe_archive_error.py)&#93;</code>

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
<summary><code>def list_archives(x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.archives.list_archives(XAmzTargetListArchives.AWS_EVENTS_LIST_ARCHIVES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchivesErrorBody
```

**Async**

```python
try:
    await async_client.archives.list_archives(XAmzTargetListArchives.AWS_EVENTS_LIST_ARCHIVES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArchivesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListArchivesErrorBody](amazon_eventbridge/errors/list_archives_error.py)&#93;</code>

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
<summary><code>def update_archive(x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.archives.update_archive(XAmzTargetUpdateArchive.AWS_EVENTS_UPDATE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveErrorBody
```

**Async**

```python
try:
    await async_client.archives.update_archive(XAmzTargetUpdateArchive.AWS_EVENTS_UPDATE_ARCHIVE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateArchiveErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UpdateArchiveErrorBody](amazon_eventbridge/errors/update_archive_error.py)&#93;</code>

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
<summary><code>def create_connection(x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.connection_api.create_connection(XAmzTargetAmazonEventBridgeConnectionApi.AWS_EVENTS_CREATE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectionErrorBody
```

**Async**

```python
try:
    await async_client.connection_api.create_connection(
        XAmzTargetAmazonEventBridgeConnectionApi.AWS_EVENTS_CREATE_CONNECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateConnectionErrorBody](amazon_eventbridge/errors/create_connection_error.py)&#93;</code>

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
<summary><code>def delete_connection(x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.connection_api.delete_connection(XAmzTargetDeleteConnection.AWS_EVENTS_DELETE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
```

**Async**

```python
try:
    await async_client.connection_api.delete_connection(XAmzTargetDeleteConnection.AWS_EVENTS_DELETE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteConnectionErrorBody](amazon_eventbridge/errors/delete_connection_error.py)&#93;</code>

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
<summary><code>def describe_connection(x_amz_target: XAmzTargetDescribeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.connection_api.describe_connection(XAmzTargetDescribeConnection.AWS_EVENTS_DESCRIBE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectionErrorBody
```

**Async**

```python
try:
    await async_client.connection_api.describe_connection(XAmzTargetDescribeConnection.AWS_EVENTS_DESCRIBE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeConnectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeConnectionErrorBody](amazon_eventbridge/errors/describe_connection_error.py)&#93;</code>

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
<summary><code>def list_connections(x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.connection_api.list_connections(XAmzTargetListConnections.AWS_EVENTS_LIST_CONNECTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectionsErrorBody
```

**Async**

```python
try:
    await async_client.connection_api.list_connections(XAmzTargetListConnections.AWS_EVENTS_LIST_CONNECTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListConnectionsErrorBody](amazon_eventbridge/errors/list_connections_error.py)&#93;</code>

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
<summary><code>def update_connection(x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.connection_api.update_connection(XAmzTargetUpdateConnection.AWS_EVENTS_UPDATE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
```

**Async**

```python
try:
    await async_client.connection_api.update_connection(XAmzTargetUpdateConnection.AWS_EVENTS_UPDATE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UpdateConnectionErrorBody](amazon_eventbridge/errors/update_connection_error.py)&#93;</code>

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
<summary><code>def create_endpoint(x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.endpoint_api.create_endpoint(XAmzTargetAmazonEventBridgeEndpointApi.AWS_EVENTS_CREATE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEndpointErrorBody
```

**Async**

```python
try:
    await async_client.endpoint_api.create_endpoint(XAmzTargetAmazonEventBridgeEndpointApi.AWS_EVENTS_CREATE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateEndpointErrorBody](amazon_eventbridge/errors/create_endpoint_error.py)&#93;</code>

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
<summary><code>def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.endpoint_api.delete_endpoint(XAmzTargetDeleteEndpoint.AWS_EVENTS_DELETE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEndpointErrorBody
```

**Async**

```python
try:
    await async_client.endpoint_api.delete_endpoint(XAmzTargetDeleteEndpoint.AWS_EVENTS_DELETE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteEndpointErrorBody](amazon_eventbridge/errors/delete_endpoint_error.py)&#93;</code>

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
<summary><code>def describe_endpoint(x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.endpoint_api.describe_endpoint(XAmzTargetDescribeEndpoint.AWS_EVENTS_DESCRIBE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEndpointErrorBody
```

**Async**

```python
try:
    await async_client.endpoint_api.describe_endpoint(XAmzTargetDescribeEndpoint.AWS_EVENTS_DESCRIBE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeEndpointErrorBody](amazon_eventbridge/errors/describe_endpoint_error.py)&#93;</code>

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
<summary><code>def list_endpoints(x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.endpoint_api.list_endpoints(XAmzTargetListEndpoints.AWS_EVENTS_LIST_ENDPOINTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEndpointsErrorBody
```

**Async**

```python
try:
    await async_client.endpoint_api.list_endpoints(XAmzTargetListEndpoints.AWS_EVENTS_LIST_ENDPOINTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEndpointsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListEndpointsErrorBody](amazon_eventbridge/errors/list_endpoints_error.py)&#93;</code>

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
<summary><code>def update_endpoint(x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.endpoint_api.update_endpoint(XAmzTargetUpdateEndpoint.AWS_EVENTS_UPDATE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEndpointErrorBody
```

**Async**

```python
try:
    await async_client.endpoint_api.update_endpoint(XAmzTargetUpdateEndpoint.AWS_EVENTS_UPDATE_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEndpointErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UpdateEndpointErrorBody](amazon_eventbridge/errors/update_endpoint_error.py)&#93;</code>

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
<summary><code>def create_event_bus(x_amz_target: XAmzTargetAmazonEventBridgeEventBusApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_bus_api.create_event_bus(XAmzTargetAmazonEventBridgeEventBusApi.AWS_EVENTS_CREATE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventBusErrorBody
```

**Async**

```python
try:
    await async_client.event_bus_api.create_event_bus(
        XAmzTargetAmazonEventBridgeEventBusApi.AWS_EVENTS_CREATE_EVENT_BUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventBusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateEventBusErrorBody](amazon_eventbridge/errors/create_event_bus_error.py)&#93;</code>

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
<summary><code>def delete_event_bus(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_bus_api.delete_event_bus(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventBusErrorBody
```

**Async**

```python
try:
    await async_client.event_bus_api.delete_event_bus(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventBusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteEventBusErrorBody](amazon_eventbridge/errors/delete_event_bus_error.py)&#93;</code>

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
<summary><code>def describe_event_bus(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_bus_api.describe_event_bus(XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventBusErrorBody
```

**Async**

```python
try:
    await async_client.event_bus_api.describe_event_bus(XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventBusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeEventBusErrorBody](amazon_eventbridge/errors/describe_event_bus_error.py)&#93;</code>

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
<summary><code>def update_event_bus(x_amz_target: XAmzTargetUpdateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_bus_api.update_event_bus(XAmzTargetUpdateEventBus.AWS_EVENTS_UPDATE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEventBusErrorBody
```

**Async**

```python
try:
    await async_client.event_bus_api.update_event_bus(XAmzTargetUpdateEventBus.AWS_EVENTS_UPDATE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEventBusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UpdateEventBusErrorBody](amazon_eventbridge/errors/update_event_bus_error.py)&#93;</code>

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
<summary><code>def create_event_bus2(x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_buses.create_event_bus2(XAmzTargetCreateEventBus.AWS_EVENTS_CREATE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventBus2ErrorBody
```

**Async**

```python
try:
    await async_client.event_buses.create_event_bus2(XAmzTargetCreateEventBus.AWS_EVENTS_CREATE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventBus2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreateEventBus2ErrorBody](amazon_eventbridge/errors/create_event_bus2_error.py)&#93;</code>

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
<summary><code>def delete_event_bus2(x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_buses.delete_event_bus2(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventBus2ErrorBody
```

**Async**

```python
try:
    await async_client.event_buses.delete_event_bus2(XAmzTargetDeleteEventBus.AWS_EVENTS_DELETE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventBus2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteEventBus2ErrorBody](amazon_eventbridge/errors/delete_event_bus2_error.py)&#93;</code>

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
<summary><code>def describe_event_bus2(x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_buses.describe_event_bus2(XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventBus2ErrorBody
```

**Async**

```python
try:
    await async_client.event_buses.describe_event_bus2(XAmzTargetDescribeEventBus.AWS_EVENTS_DESCRIBE_EVENT_BUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventBus2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeEventBus2ErrorBody](amazon_eventbridge/errors/describe_event_bus2_error.py)&#93;</code>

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
<summary><code>def list_event_buses(x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_buses.list_event_buses(XAmzTargetAmazonEventBridgeEventBusesApi.AWS_EVENTS_LIST_EVENT_BUSES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventBusesErrorBody
```

**Async**

```python
try:
    await async_client.event_buses.list_event_buses(
        XAmzTargetAmazonEventBridgeEventBusesApi.AWS_EVENTS_LIST_EVENT_BUSES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventBusesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListEventBusesErrorBody](amazon_eventbridge/errors/list_event_buses_error.py)&#93;</code>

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
<summary><code>def put_events(x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.events.put_events(XAmzTargetAmazonEventBridgeEventsApi.AWS_EVENTS_PUT_EVENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutEventsErrorBody
```

**Async**

```python
try:
    await async_client.events.put_events(XAmzTargetAmazonEventBridgeEventsApi.AWS_EVENTS_PUT_EVENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutEventsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[PutEventsErrorBody](amazon_eventbridge/errors/put_events_error.py)&#93;</code>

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
<summary><code>def activate_event_source(x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.activate_event_source(XAmzTargetAmazonEventBridgeOperationsApi.AWS_EVENTS_ACTIVATE_EVENT_SOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ActivateEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.activate_event_source(
        XAmzTargetAmazonEventBridgeOperationsApi.AWS_EVENTS_ACTIVATE_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ActivateEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ActivateEventSourceErrorBody](amazon_eventbridge/errors/activate_event_source_error.py)&#93;</code>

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
<summary><code>def deactivate_event_source(x_amz_target: XAmzTargetDeactivateEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.deactivate_event_source(XAmzTargetDeactivateEventSource.AWS_EVENTS_DEACTIVATE_EVENT_SOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeactivateEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.deactivate_event_source(
        XAmzTargetDeactivateEventSource.AWS_EVENTS_DEACTIVATE_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeactivateEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeactivateEventSourceErrorBody](amazon_eventbridge/errors/deactivate_event_source_error.py)&#93;</code>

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
<summary><code>def deauthorize_connection(x_amz_target: XAmzTargetDeauthorizeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.deauthorize_connection(XAmzTargetDeauthorizeConnection.AWS_EVENTS_DEAUTHORIZE_CONNECTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeauthorizeConnectionErrorBody
```

**Async**

```python
try:
    await async_client.operations.deauthorize_connection(
        XAmzTargetDeauthorizeConnection.AWS_EVENTS_DEAUTHORIZE_CONNECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeauthorizeConnectionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeauthorizeConnectionErrorBody](amazon_eventbridge/errors/deauthorize_connection_error.py)&#93;</code>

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
<summary><code>def describe_event_source(x_amz_target: XAmzTargetDescribeEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_event_source(XAmzTargetDescribeEventSource.AWS_EVENTS_DESCRIBE_EVENT_SOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_event_source(XAmzTargetDescribeEventSource.AWS_EVENTS_DESCRIBE_EVENT_SOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeEventSourceErrorBody](amazon_eventbridge/errors/describe_event_source_error.py)&#93;</code>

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
<summary><code>def list_event_sources(x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_event_sources(XAmzTargetListEventSources.AWS_EVENTS_LIST_EVENT_SOURCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventSourcesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_event_sources(XAmzTargetListEventSources.AWS_EVENTS_LIST_EVENT_SOURCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventSourcesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListEventSourcesErrorBody](amazon_eventbridge/errors/list_event_sources_error.py)&#93;</code>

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
<summary><code>def list_partner_event_source_accounts(x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_partner_event_source_accounts(
        XAmzTargetListPartnerEventSourceAccounts.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCE_ACCOUNTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnerEventSourceAccountsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_partner_event_source_accounts(
        XAmzTargetListPartnerEventSourceAccounts.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCE_ACCOUNTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnerEventSourceAccountsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListPartnerEventSourceAccountsErrorBody](amazon_eventbridge/errors/list_partner_event_source_accounts_error.py)&#93;</code>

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
<summary><code>def list_rule_names_by_target(x_amz_target: XAmzTargetListRuleNamesByTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_rule_names_by_target(XAmzTargetListRuleNamesByTarget.AWS_EVENTS_LIST_RULE_NAMES_BY_TARGET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleNamesByTargetErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_rule_names_by_target(
        XAmzTargetListRuleNamesByTarget.AWS_EVENTS_LIST_RULE_NAMES_BY_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleNamesByTargetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListRuleNamesByTargetErrorBody](amazon_eventbridge/errors/list_rule_names_by_target_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_tags_for_resource(XAmzTargetListTagsForResource.AWS_EVENTS_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.AWS_EVENTS_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_eventbridge/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def put_partner_events(x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.put_partner_events(XAmzTargetPutPartnerEvents.AWS_EVENTS_PUT_PARTNER_EVENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPartnerEventsErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_partner_events(XAmzTargetPutPartnerEvents.AWS_EVENTS_PUT_PARTNER_EVENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPartnerEventsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[PutPartnerEventsErrorBody](amazon_eventbridge/errors/put_partner_events_error.py)&#93;</code>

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
<summary><code>def put_permission(x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.put_permission(XAmzTargetPutPermission.AWS_EVENTS_PUT_PERMISSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPermissionErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_permission(XAmzTargetPutPermission.AWS_EVENTS_PUT_PERMISSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPermissionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[PutPermissionErrorBody](amazon_eventbridge/errors/put_permission_error.py)&#93;</code>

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
<summary><code>def remove_permission(x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.remove_permission(XAmzTargetRemovePermission.AWS_EVENTS_REMOVE_PERMISSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemovePermissionErrorBody
```

**Async**

```python
try:
    await async_client.operations.remove_permission(XAmzTargetRemovePermission.AWS_EVENTS_REMOVE_PERMISSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemovePermissionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[RemovePermissionErrorBody](amazon_eventbridge/errors/remove_permission_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.tag_resource(XAmzTargetTagResource.AWS_EVENTS_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.AWS_EVENTS_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_eventbridge/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def test_event_pattern(x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.test_event_pattern(XAmzTargetTestEventPattern.AWS_EVENTS_TEST_EVENT_PATTERN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestEventPatternErrorBody
```

**Async**

```python
try:
    await async_client.operations.test_event_pattern(XAmzTargetTestEventPattern.AWS_EVENTS_TEST_EVENT_PATTERN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestEventPatternErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[TestEventPatternErrorBody](amazon_eventbridge/errors/test_event_pattern_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.untag_resource(XAmzTargetUntagResource.AWS_EVENTS_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.AWS_EVENTS_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_eventbridge/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def create_partner_event_source(x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partner_event_source_api.create_partner_event_source(
        XAmzTargetAmazonEventBridgePartnerEventSourceApi.AWS_EVENTS_CREATE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePartnerEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.partner_event_source_api.create_partner_event_source(
        XAmzTargetAmazonEventBridgePartnerEventSourceApi.AWS_EVENTS_CREATE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePartnerEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CreatePartnerEventSourceErrorBody](amazon_eventbridge/errors/create_partner_event_source_error.py)&#93;</code>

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
<summary><code>def delete_partner_event_source(x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partner_event_source_api.delete_partner_event_source(
        XAmzTargetDeletePartnerEventSource.AWS_EVENTS_DELETE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePartnerEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.partner_event_source_api.delete_partner_event_source(
        XAmzTargetDeletePartnerEventSource.AWS_EVENTS_DELETE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePartnerEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeletePartnerEventSourceErrorBody](amazon_eventbridge/errors/delete_partner_event_source_error.py)&#93;</code>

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
<summary><code>def describe_partner_event_source(x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partner_event_source_api.describe_partner_event_source(
        XAmzTargetDescribePartnerEventSource.AWS_EVENTS_DESCRIBE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePartnerEventSourceErrorBody
```

**Async**

```python
try:
    await async_client.partner_event_source_api.describe_partner_event_source(
        XAmzTargetDescribePartnerEventSource.AWS_EVENTS_DESCRIBE_PARTNER_EVENT_SOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePartnerEventSourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribePartnerEventSourceErrorBody](amazon_eventbridge/errors/describe_partner_event_source_error.py)&#93;</code>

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
<summary><code>def list_partner_event_sources(x_amz_target: XAmzTargetListPartnerEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partner_event_source_api.list_partner_event_sources(
        XAmzTargetListPartnerEventSources.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnerEventSourcesErrorBody
```

**Async**

```python
try:
    await async_client.partner_event_source_api.list_partner_event_sources(
        XAmzTargetListPartnerEventSources.AWS_EVENTS_LIST_PARTNER_EVENT_SOURCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnerEventSourcesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListPartnerEventSourcesErrorBody](amazon_eventbridge/errors/list_partner_event_sources_error.py)&#93;</code>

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
<summary><code>def cancel_replay(x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.replay_api.cancel_replay(XAmzTargetAmazonEventBridgeReplayApi.AWS_EVENTS_CANCEL_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelReplayErrorBody
```

**Async**

```python
try:
    await async_client.replay_api.cancel_replay(XAmzTargetAmazonEventBridgeReplayApi.AWS_EVENTS_CANCEL_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelReplayErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[CancelReplayErrorBody](amazon_eventbridge/errors/cancel_replay_error.py)&#93;</code>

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
<summary><code>def describe_replay(x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.replay_api.describe_replay(XAmzTargetDescribeReplay.AWS_EVENTS_DESCRIBE_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReplayErrorBody
```

**Async**

```python
try:
    await async_client.replay_api.describe_replay(XAmzTargetDescribeReplay.AWS_EVENTS_DESCRIBE_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReplayErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeReplayErrorBody](amazon_eventbridge/errors/describe_replay_error.py)&#93;</code>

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
<summary><code>def list_replays(x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.replay_api.list_replays(XAmzTargetListReplays.AWS_EVENTS_LIST_REPLAYS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReplaysErrorBody
```

**Async**

```python
try:
    await async_client.replay_api.list_replays(XAmzTargetListReplays.AWS_EVENTS_LIST_REPLAYS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReplaysErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListReplaysErrorBody](amazon_eventbridge/errors/list_replays_error.py)&#93;</code>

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
<summary><code>def start_replay(x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.replay_api.start_replay(XAmzTargetStartReplay.AWS_EVENTS_START_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartReplayErrorBody
```

**Async**

```python
try:
    await async_client.replay_api.start_replay(XAmzTargetStartReplay.AWS_EVENTS_START_REPLAY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartReplayErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[StartReplayErrorBody](amazon_eventbridge/errors/start_replay_error.py)&#93;</code>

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
<summary><code>def delete_rule(x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.delete_rule(XAmzTargetAmazonEventBridgeRulesApi.AWS_EVENTS_DELETE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRuleErrorBody
```

**Async**

```python
try:
    await async_client.rules.delete_rule(XAmzTargetAmazonEventBridgeRulesApi.AWS_EVENTS_DELETE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DeleteRuleErrorBody](amazon_eventbridge/errors/delete_rule_error.py)&#93;</code>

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
<summary><code>def describe_rule(x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.describe_rule(XAmzTargetDescribeRule.AWS_EVENTS_DESCRIBE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRuleErrorBody
```

**Async**

```python
try:
    await async_client.rules.describe_rule(XAmzTargetDescribeRule.AWS_EVENTS_DESCRIBE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DescribeRuleErrorBody](amazon_eventbridge/errors/describe_rule_error.py)&#93;</code>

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
<summary><code>def disable_rule(x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.disable_rule(XAmzTargetDisableRule.AWS_EVENTS_DISABLE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableRuleErrorBody
```

**Async**

```python
try:
    await async_client.rules.disable_rule(XAmzTargetDisableRule.AWS_EVENTS_DISABLE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[DisableRuleErrorBody](amazon_eventbridge/errors/disable_rule_error.py)&#93;</code>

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
<summary><code>def enable_rule(x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.enable_rule(XAmzTargetEnableRule.AWS_EVENTS_ENABLE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableRuleErrorBody
```

**Async**

```python
try:
    await async_client.rules.enable_rule(XAmzTargetEnableRule.AWS_EVENTS_ENABLE_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[EnableRuleErrorBody](amazon_eventbridge/errors/enable_rule_error.py)&#93;</code>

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
<summary><code>def list_rules(x_amz_target: XAmzTargetListRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.list_rules(XAmzTargetListRules.AWS_EVENTS_LIST_RULES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesErrorBody
```

**Async**

```python
try:
    await async_client.rules.list_rules(XAmzTargetListRules.AWS_EVENTS_LIST_RULES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListRulesErrorBody](amazon_eventbridge/errors/list_rules_error.py)&#93;</code>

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
<summary><code>def put_rule(x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.rules.put_rule(XAmzTargetPutRule.AWS_EVENTS_PUT_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRuleErrorBody
```

**Async**

```python
try:
    await async_client.rules.put_rule(XAmzTargetPutRule.AWS_EVENTS_PUT_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[PutRuleErrorBody](amazon_eventbridge/errors/put_rule_error.py)&#93;</code>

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
<summary><code>def list_targets_by_rule(x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.targets.list_targets_by_rule(XAmzTargetAmazonEventBridgeTargetsApi.AWS_EVENTS_LIST_TARGETS_BY_RULE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetsByRuleErrorBody
```

**Async**

```python
try:
    await async_client.targets.list_targets_by_rule(
        XAmzTargetAmazonEventBridgeTargetsApi.AWS_EVENTS_LIST_TARGETS_BY_RULE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTargetsByRuleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[ListTargetsByRuleErrorBody](amazon_eventbridge/errors/list_targets_by_rule_error.py)&#93;</code>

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
<summary><code>def put_targets(x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.targets.put_targets(XAmzTargetPutTargets.AWS_EVENTS_PUT_TARGETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTargetsErrorBody
```

**Async**

```python
try:
    await async_client.targets.put_targets(XAmzTargetPutTargets.AWS_EVENTS_PUT_TARGETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTargetsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[PutTargetsErrorBody](amazon_eventbridge/errors/put_targets_error.py)&#93;</code>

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
<summary><code>def remove_targets(x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.targets.remove_targets(XAmzTargetRemoveTargets.AWS_EVENTS_REMOVE_TARGETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTargetsErrorBody
```

**Async**

```python
try:
    await async_client.targets.remove_targets(XAmzTargetRemoveTargets.AWS_EVENTS_REMOVE_TARGETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTargetsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_eventbridge/core/exceptions.py)&#91;[RemoveTargetsErrorBody](amazon_eventbridge/errors/remove_targets_error.py)&#93;</code>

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

