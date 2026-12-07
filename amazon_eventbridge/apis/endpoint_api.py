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
from ..errors.create_endpoint_error import CreateEndpointErrorBody, create_endpoint_error_mapper
from ..errors.delete_endpoint_error import DeleteEndpointErrorBody, delete_endpoint_error_mapper
from ..errors.describe_endpoint_error import DescribeEndpointErrorBody, describe_endpoint_error_mapper
from ..errors.list_endpoints_error import ListEndpointsErrorBody, list_endpoints_error_mapper
from ..errors.update_endpoint_error import UpdateEndpointErrorBody, update_endpoint_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_endpoint_api import XAmzTargetAmazonEventBridgeEndpointApiOrStr
from ..models.enums.x_amz_target_delete_endpoint import XAmzTargetDeleteEndpointOrStr
from ..models.enums.x_amz_target_describe_endpoint import XAmzTargetDescribeEndpointOrStr
from ..models.enums.x_amz_target_list_endpoints import XAmzTargetListEndpointsOrStr
from ..models.enums.x_amz_target_update_endpoint import XAmzTargetUpdateEndpointOrStr
from ..server.server import Server


class EndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointApiWithRawResponse(client, server, auth)

    def create_endpoint(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a global endpoint. Global endpoints improve your application's availability by making it
        regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region.
        You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary
        Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the
        health check reports a "healthy" state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException LimitExceededException; ResourceAlreadyExistsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_endpoint(x_amz_target, request_options=request_options))

    def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Delete an existing global endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_endpoint(x_amz_target, request_options=request_options))

    def describe_endpoint(
        self, x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Get the information about an existing global endpoint. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoint(x_amz_target, request_options=request_options))

    def list_endpoints(
        self, x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List the global endpoints associated with this account. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_endpoints(x_amz_target, request_options=request_options))

    def update_endpoint(
        self, x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Update an existing endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_endpoint(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointApiWithRawResponse(client, server, auth)

    async def create_endpoint(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a global endpoint. Global endpoints improve your application's availability by making it
        regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region.
        You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary
        Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the
        health check reports a "healthy" state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException LimitExceededException; ResourceAlreadyExistsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_endpoint(x_amz_target, request_options=request_options))

    async def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete an existing global endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_endpoint(x_amz_target, request_options=request_options))

    async def describe_endpoint(
        self, x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Get the information about an existing global endpoint. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_endpoint(x_amz_target, request_options=request_options))

    async def list_endpoints(
        self, x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """List the global endpoints associated with this account. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_endpoints(x_amz_target, request_options=request_options))

    async def update_endpoint(
        self, x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Update an existing endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_endpoint(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEndpointApiWithRawResponse:
        return self._with_raw_response


class EndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_endpoint(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEndpointErrorBody]:
        """Creates a global endpoint. Global endpoints improve your application's availability by making it
        regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region.
        You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary
        Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the
        health check reports a "healthy" state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEndpointApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpointErrorBody]:
        """Delete an existing global endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_endpoint_error_mapper,
            request_options=request_options,
        )

    def describe_endpoint(
        self, x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEndpointErrorBody]:
        """Get the information about an existing global endpoint. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoint"),
            headers=[
                param[XAmzTargetDescribeEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_endpoints(
        self, x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEndpointsErrorBody]:
        """List the global endpoints associated with this account. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEndpoints"),
            headers=[
                param[XAmzTargetListEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_endpoints_error_mapper,
            request_options=request_options,
        )

    def update_endpoint(
        self, x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEndpointErrorBody]:
        """Update an existing endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEndpoint"),
            headers=[
                param[XAmzTargetUpdateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_endpoint(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEndpointApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEndpointErrorBody]:
        """Creates a global endpoint. Global endpoints improve your application's availability by making it
        regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region.
        You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary
        Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the
        health check reports a "healthy" state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEndpoint"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEndpointApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_endpoint(
        self, x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEndpointErrorBody]:
        """Delete an existing global endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEndpoint"),
            headers=[
                param[XAmzTargetDeleteEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_endpoint_error_mapper,
            request_options=request_options,
        )

    async def describe_endpoint(
        self, x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEndpointErrorBody]:
        """Get the information about an existing global endpoint. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoint"),
            headers=[
                param[XAmzTargetDescribeEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_endpoints(
        self, x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEndpointsErrorBody]:
        """List the global endpoints associated with this account. For more information about global endpoints, see
        Making applications Regional-fault tolerant with global endpoints and event replication in the Amazon
        EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEndpoints"),
            headers=[
                param[XAmzTargetListEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_endpoints_error_mapper,
            request_options=request_options,
        )

    async def update_endpoint(
        self, x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEndpointErrorBody]:
        """Update an existing endpoint. For more information about global endpoints, see Making applications
        Regional-fault tolerant with global endpoints and event replication in the Amazon EventBridge User Guide .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEndpoint"),
            headers=[
                param[XAmzTargetUpdateEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_endpoint_error_mapper,
            request_options=request_options,
        )
