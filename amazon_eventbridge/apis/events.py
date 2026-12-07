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
from ..errors.put_events_error import PutEventsErrorBody, put_events_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_events_api import XAmzTargetAmazonEventBridgeEventsApiOrStr
from ..server.server import Server


class Events:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventsWithRawResponse(client, server, auth)

    def put_events(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sends custom events to Amazon EventBridge so that they can be matched to rules. You can batch multiple event
        entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate
        the entry size before you send the events. For more information, see Calculating PutEvents event entry size in
        the Amazon EventBridge User Guide . PutEvents accepts the data in JSON format. For the JSON number (integer)
        data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of
        9,223,372,036,854,775,807. PutEvents will only process nested JSON up to 1000 levels deep.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_events(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        return self._with_raw_response


class AsyncEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventsWithRawResponse(client, server, auth)

    async def put_events(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sends custom events to Amazon EventBridge so that they can be matched to rules. You can batch multiple event
        entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate
        the entry size before you send the events. For more information, see Calculating PutEvents event entry size in
        the Amazon EventBridge User Guide . PutEvents accepts the data in JSON format. For the JSON number (integer)
        data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of
        9,223,372,036,854,775,807. PutEvents will only process nested JSON up to 1000 levels deep.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_events(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        return self._with_raw_response


class EventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_events(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEventsErrorBody]:
        """Sends custom events to Amazon EventBridge so that they can be matched to rules. You can batch multiple event
        entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate
        the entry size before you send the events. For more information, see Calculating PutEvents event entry size in
        the Amazon EventBridge User Guide . PutEvents accepts the data in JSON format. For the JSON number (integer)
        data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of
        9,223,372,036,854,775,807. PutEvents will only process nested JSON up to 1000 levels deep.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEvents"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEventsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_events_error_mapper,
            request_options=request_options,
        )


class AsyncEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_events(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeEventsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEventsErrorBody]:
        """Sends custom events to Amazon EventBridge so that they can be matched to rules. You can batch multiple event
        entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate
        the entry size before you send the events. For more information, see Calculating PutEvents event entry size in
        the Amazon EventBridge User Guide . PutEvents accepts the data in JSON format. For the JSON number (integer)
        data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of
        9,223,372,036,854,775,807. PutEvents will only process nested JSON up to 1000 levels deep.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEvents"),
            headers=[
                param[XAmzTargetAmazonEventBridgeEventsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_events_error_mapper,
            request_options=request_options,
        )
