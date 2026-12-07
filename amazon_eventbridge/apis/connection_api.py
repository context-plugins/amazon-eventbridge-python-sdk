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
from ..errors.create_connection_error import CreateConnectionErrorBody, create_connection_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.describe_connection_error import DescribeConnectionErrorBody, describe_connection_error_mapper
from ..errors.list_connections_error import ListConnectionsErrorBody, list_connections_error_mapper
from ..errors.update_connection_error import UpdateConnectionErrorBody, update_connection_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_connection_api import XAmzTargetAmazonEventBridgeConnectionApiOrStr
from ..models.enums.x_amz_target_delete_connection import XAmzTargetDeleteConnectionOrStr
from ..models.enums.x_amz_target_describe_connection import XAmzTargetDescribeConnectionOrStr
from ..models.enums.x_amz_target_list_connections import XAmzTargetListConnectionsOrStr
from ..models.enums.x_amz_target_update_connection import XAmzTargetUpdateConnectionOrStr
from ..server.server import Server


class ConnectionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionApiWithRawResponse(client, server, auth)

    def create_connection(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection. A connection defines the authorization type and credentials to use for authorization
        with an API destination HTTP endpoint. For more information, see Connections for endpoint targets in the Amazon
        EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException; ThrottlingException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_connection(x_amz_target, request_options=request_options))

    def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_connection(x_amz_target, request_options=request_options))

    def describe_connection(
        self, x_amz_target: XAmzTargetDescribeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_connection(x_amz_target, request_options=request_options))

    def list_connections(
        self, x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of connections from the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_connections(x_amz_target, request_options=request_options))

    def update_connection(
        self, x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates settings for a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConcurrentModificationException; LimitExceededException;
                ResourceNotFoundException; ThrottlingException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_connection(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ConnectionApiWithRawResponse:
        return self._with_raw_response


class AsyncConnectionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionApiWithRawResponse(client, server, auth)

    async def create_connection(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection. A connection defines the authorization type and credentials to use for authorization
        with an API destination HTTP endpoint. For more information, see Connections for endpoint targets in the Amazon
        EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException; ThrottlingException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_connection(x_amz_target, request_options=request_options))

    async def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_connection(x_amz_target, request_options=request_options))

    async def describe_connection(
        self,
        x_amz_target: XAmzTargetDescribeConnectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_connection(x_amz_target, request_options=request_options))

    async def list_connections(
        self, x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of connections from the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_connections(x_amz_target, request_options=request_options))

    async def update_connection(
        self, x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates settings for a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ConcurrentModificationException; LimitExceededException;
                ResourceNotFoundException; ThrottlingException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_connection(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncConnectionApiWithRawResponse:
        return self._with_raw_response


class ConnectionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connection(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateConnectionErrorBody]:
        """Creates a connection. A connection defines the authorization type and credentials to use for authorization
        with an API destination HTTP endpoint. For more information, see Connections for endpoint targets in the Amazon
        EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateConnection"),
            headers=[
                param[XAmzTargetAmazonEventBridgeConnectionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConnectionErrorBody]:
        """Deletes a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnection"),
            headers=[
                param[XAmzTargetDeleteConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def describe_connection(
        self, x_amz_target: XAmzTargetDescribeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeConnectionErrorBody]:
        """Retrieves details about a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConnection"),
            headers=[
                param[XAmzTargetDescribeConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_connection_error_mapper,
            request_options=request_options,
        )

    def list_connections(
        self, x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListConnectionsErrorBody]:
        """Retrieves a list of connections from the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConnections"),
            headers=[
                param[XAmzTargetListConnectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_connections_error_mapper,
            request_options=request_options,
        )

    def update_connection(
        self, x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateConnectionErrorBody]:
        """Updates settings for a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateConnection"),
            headers=[
                param[XAmzTargetUpdateConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connection(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeConnectionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateConnectionErrorBody]:
        """Creates a connection. A connection defines the authorization type and credentials to use for authorization
        with an API destination HTTP endpoint. For more information, see Connections for endpoint targets in the Amazon
        EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateConnection"),
            headers=[
                param[XAmzTargetAmazonEventBridgeConnectionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_connection(
        self, x_amz_target: XAmzTargetDeleteConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConnectionErrorBody]:
        """Deletes a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnection"),
            headers=[
                param[XAmzTargetDeleteConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def describe_connection(
        self,
        x_amz_target: XAmzTargetDescribeConnectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConnectionErrorBody]:
        """Retrieves details about a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConnection"),
            headers=[
                param[XAmzTargetDescribeConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_connection_error_mapper,
            request_options=request_options,
        )

    async def list_connections(
        self, x_amz_target: XAmzTargetListConnectionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListConnectionsErrorBody]:
        """Retrieves a list of connections from the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConnections"),
            headers=[
                param[XAmzTargetListConnectionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_connections_error_mapper,
            request_options=request_options,
        )

    async def update_connection(
        self, x_amz_target: XAmzTargetUpdateConnectionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateConnectionErrorBody]:
        """Updates settings for a connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateConnection"),
            headers=[
                param[XAmzTargetUpdateConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )
