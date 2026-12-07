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
from ..errors.create_event_bus2_error import CreateEventBus2ErrorBody, create_event_bus2_error_mapper
from ..errors.delete_event_bus2_error import DeleteEventBus2ErrorBody, delete_event_bus2_error_mapper
from ..errors.describe_event_bus2_error import DescribeEventBus2ErrorBody, describe_event_bus2_error_mapper
from ..errors.list_event_buses_error import ListEventBusesErrorBody, list_event_buses_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_event_buses_api import (
    XAmzTargetAmazonEventBridgeEventBusesApiOrStr,
)
from ..models.enums.x_amz_target_create_event_bus import XAmzTargetCreateEventBusOrStr
from ..models.enums.x_amz_target_delete_event_bus import XAmzTargetDeleteEventBusOrStr
from ..models.enums.x_amz_target_describe_event_bus import XAmzTargetDescribeEventBusOrStr
from ..server.server import Server


class EventBuses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventBusesWithRawResponse(client, server, auth)

    def create_event_bus2(
        self, x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new event bus within your account. This can be a custom event bus which you can use to receive
        events from your custom applications and services, or it can be a partner event bus which can be matched to a
        partner event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; LimitExceededException;
                OperationDisabledException; ResourceAlreadyExistsException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_event_bus2(x_amz_target, request_options=request_options))

    def delete_event_bus2(
        self, x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to
        be deleted. You can't delete your account's default event bus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_event_bus2(x_amz_target, request_options=request_options))

    def describe_event_bus2(
        self, x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays details about an event bus in your account. This can include the external Amazon Web Services
        accounts that are permitted to write events to your default event bus, and the associated policy. For custom
        event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your
        account to receive events from other accounts on its default event bus, use PutPermission. For more information
        about partner event buses, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_bus2(x_amz_target, request_options=request_options))

    def list_event_buses(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event buses in your account, including the default event bus, custom event buses, and partner
        event buses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_event_buses(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventBusesWithRawResponse:
        return self._with_raw_response


class AsyncEventBuses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventBusesWithRawResponse(client, server, auth)

    async def create_event_bus2(
        self, x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new event bus within your account. This can be a custom event bus which you can use to receive
        events from your custom applications and services, or it can be a partner event bus which can be matched to a
        partner event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; LimitExceededException;
                OperationDisabledException; ResourceAlreadyExistsException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_event_bus2(x_amz_target, request_options=request_options))

    async def delete_event_bus2(
        self, x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to
        be deleted. You can't delete your account's default event bus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_event_bus2(x_amz_target, request_options=request_options))

    async def describe_event_bus2(
        self, x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Displays details about an event bus in your account. This can include the external Amazon Web Services
        accounts that are permitted to write events to your default event bus, and the associated policy. For custom
        event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your
        account to receive events from other accounts on its default event bus, use PutPermission. For more information
        about partner event buses, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_event_bus2(x_amz_target, request_options=request_options))

    async def list_event_buses(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event buses in your account, including the default event bus, custom event buses, and partner
        event buses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_event_buses(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventBusesWithRawResponse:
        return self._with_raw_response


class EventBusesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_bus2(
        self, x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEventBus2ErrorBody]:
        """Creates a new event bus within your account. This can be a custom event bus which you can use to receive
        events from your custom applications and services, or it can be a partner event bus which can be matched to a
        partner event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventBus"),
            headers=[
                param[XAmzTargetCreateEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_event_bus2_error_mapper,
            request_options=request_options,
        )

    def delete_event_bus2(
        self, x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEventBus2ErrorBody]:
        """Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to
        be deleted. You can't delete your account's default event bus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventBus"),
            headers=[
                param[XAmzTargetDeleteEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_bus2_error_mapper,
            request_options=request_options,
        )

    def describe_event_bus2(
        self, x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventBus2ErrorBody]:
        """Displays details about an event bus in your account. This can include the external Amazon Web Services
        accounts that are permitted to write events to your default event bus, and the associated policy. For custom
        event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your
        account to receive events from other accounts on its default event bus, use PutPermission. For more information
        about partner event buses, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventBus"),
            headers=[
                param[XAmzTargetDescribeEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_bus2_error_mapper,
            request_options=request_options,
        )

    def list_event_buses(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventBusesErrorBody]:
        """Lists all the event buses in your account, including the default event bus, custom event buses, and partner
        event buses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventBuses"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEventBusesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_event_buses_error_mapper,
            request_options=request_options,
        )


class AsyncEventBusesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_bus2(
        self, x_amz_target: XAmzTargetCreateEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEventBus2ErrorBody]:
        """Creates a new event bus within your account. This can be a custom event bus which you can use to receive
        events from your custom applications and services, or it can be a partner event bus which can be matched to a
        partner event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEventBus"),
            headers=[
                param[XAmzTargetCreateEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_event_bus2_error_mapper,
            request_options=request_options,
        )

    async def delete_event_bus2(
        self, x_amz_target: XAmzTargetDeleteEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEventBus2ErrorBody]:
        """Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to
        be deleted. You can't delete your account's default event bus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventBus"),
            headers=[
                param[XAmzTargetDeleteEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_bus2_error_mapper,
            request_options=request_options,
        )

    async def describe_event_bus2(
        self, x_amz_target: XAmzTargetDescribeEventBusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventBus2ErrorBody]:
        """Displays details about an event bus in your account. This can include the external Amazon Web Services
        accounts that are permitted to write events to your default event bus, and the associated policy. For custom
        event buses and partner event buses, it displays the name, ARN, policy, state, and creation time. To enable your
        account to receive events from other accounts on its default event bus, use PutPermission. For more information
        about partner event buses, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventBus"),
            headers=[
                param[XAmzTargetDescribeEventBusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_bus2_error_mapper,
            request_options=request_options,
        )

    async def list_event_buses(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventBusesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventBusesErrorBody]:
        """Lists all the event buses in your account, including the default event bus, custom event buses, and partner
        event buses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventBuses"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEventBusesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_event_buses_error_mapper,
            request_options=request_options,
        )
