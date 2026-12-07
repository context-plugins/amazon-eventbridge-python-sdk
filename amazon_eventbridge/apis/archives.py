from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_archive_error import CreateArchiveErrorBody, create_archive_error_mapper
from ..errors.delete_archive_error import DeleteArchiveErrorBody, delete_archive_error_mapper
from ..errors.describe_archive_error import DescribeArchiveErrorBody, describe_archive_error_mapper
from ..errors.list_archives_error import ListArchivesErrorBody, list_archives_error_mapper
from ..errors.update_archive_error import UpdateArchiveErrorBody, update_archive_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_archives_api import XAmzTargetAmazonEventBridgeArchivesApiOrStr
from ..models.enums.x_amz_target_delete_archive import XAmzTargetDeleteArchiveOrStr
from ..models.enums.x_amz_target_describe_archive import XAmzTargetDescribeArchiveOrStr
from ..models.enums.x_amz_target_list_archives import XAmzTargetListArchivesOrStr
from ..models.enums.x_amz_target_update_archive import XAmzTargetUpdateArchiveOrStr
from ..server.server import Server


class Archives:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ArchivesWithRawResponse(client, server, auth)

    def create_archive(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an archive of events with the specified settings. When you create an archive, incoming events might
        not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you
        do not specify a pattern to filter events sent to the archive, all events are sent to the archive except
        replayed events. Replayed events are not sent to an archive. If you have specified that EventBridge use a
        customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer
        managed key for any archives for the event bus as well. For more information, see Encrypting archives in the
        Amazon EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ResourceAlreadyExistsException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_archive(x_amz_target, request_options=request_options))

    def delete_archive(
        self, x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_archive(x_amz_target, request_options=request_options))

    def describe_archive(
        self, x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about an archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceAlreadyExistsException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_archive(x_amz_target, request_options=request_options))

    def list_archives(
        self, x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_archives(x_amz_target, request_options=request_options))

    def update_archive(
        self, x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_archive(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ArchivesWithRawResponse:
        return self._with_raw_response


class AsyncArchives:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncArchivesWithRawResponse(client, server, auth)

    async def create_archive(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an archive of events with the specified settings. When you create an archive, incoming events might
        not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you
        do not specify a pattern to filter events sent to the archive, all events are sent to the archive except
        replayed events. Replayed events are not sent to an archive. If you have specified that EventBridge use a
        customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer
        managed key for any archives for the event bus as well. For more information, see Encrypting archives in the
        Amazon EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ResourceAlreadyExistsException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_archive(x_amz_target, request_options=request_options))

    async def delete_archive(
        self, x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_archive(x_amz_target, request_options=request_options))

    async def describe_archive(
        self, x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about an archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceAlreadyExistsException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_archive(x_amz_target, request_options=request_options))

    async def list_archives(
        self, x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_archives(x_amz_target, request_options=request_options))

    async def update_archive(
        self, x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_archive(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncArchivesWithRawResponse:
        return self._with_raw_response


class ArchivesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_archive(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateArchiveErrorBody]:
        """Creates an archive of events with the specified settings. When you create an archive, incoming events might
        not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you
        do not specify a pattern to filter events sent to the archive, all events are sent to the archive except
        replayed events. Replayed events are not sent to an archive. If you have specified that EventBridge use a
        customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer
        managed key for any archives for the event bus as well. For more information, see Encrypting archives in the
        Amazon EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateArchive"),
            headers=[
                param[XAmzTargetAmazonEventBridgeArchivesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_archive_error_mapper,
            request_options=request_options,
        )

    def delete_archive(
        self, x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteArchiveErrorBody]:
        """Deletes the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteArchive"),
            headers=[
                param[XAmzTargetDeleteArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_archive_error_mapper,
            request_options=request_options,
        )

    def describe_archive(
        self, x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeArchiveErrorBody]:
        """Retrieves details about an archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeArchive"),
            headers=[
                param[XAmzTargetDescribeArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_archive_error_mapper,
            request_options=request_options,
        )

    def list_archives(
        self, x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListArchivesErrorBody]:
        """Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListArchives"),
            headers=[
                param[XAmzTargetListArchivesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_archives_error_mapper,
            request_options=request_options,
        )

    def update_archive(
        self, x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateArchiveErrorBody]:
        """Updates the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateArchive"),
            headers=[
                param[XAmzTargetUpdateArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_archive_error_mapper,
            request_options=request_options,
        )


class AsyncArchivesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_archive(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeArchivesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateArchiveErrorBody]:
        """Creates an archive of events with the specified settings. When you create an archive, incoming events might
        not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you
        do not specify a pattern to filter events sent to the archive, all events are sent to the archive except
        replayed events. Replayed events are not sent to an archive. If you have specified that EventBridge use a
        customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer
        managed key for any archives for the event bus as well. For more information, see Encrypting archives in the
        Amazon EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateArchive"),
            headers=[
                param[XAmzTargetAmazonEventBridgeArchivesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_archive_error_mapper,
            request_options=request_options,
        )

    async def delete_archive(
        self, x_amz_target: XAmzTargetDeleteArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteArchiveErrorBody]:
        """Deletes the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteArchive"),
            headers=[
                param[XAmzTargetDeleteArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_archive_error_mapper,
            request_options=request_options,
        )

    async def describe_archive(
        self, x_amz_target: XAmzTargetDescribeArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeArchiveErrorBody]:
        """Retrieves details about an archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeArchive"),
            headers=[
                param[XAmzTargetDescribeArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_archive_error_mapper,
            request_options=request_options,
        )

    async def list_archives(
        self, x_amz_target: XAmzTargetListArchivesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListArchivesErrorBody]:
        """Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListArchives"),
            headers=[
                param[XAmzTargetListArchivesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_archives_error_mapper,
            request_options=request_options,
        )

    async def update_archive(
        self, x_amz_target: XAmzTargetUpdateArchiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateArchiveErrorBody]:
        """Updates the specified archive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateArchive"),
            headers=[
                param[XAmzTargetUpdateArchiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_archive_error_mapper,
            request_options=request_options,
        )
