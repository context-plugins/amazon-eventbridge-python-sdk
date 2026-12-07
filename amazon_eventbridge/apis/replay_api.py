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
from ..errors.cancel_replay_error import CancelReplayErrorBody, cancel_replay_error_mapper
from ..errors.describe_replay_error import DescribeReplayErrorBody, describe_replay_error_mapper
from ..errors.list_replays_error import ListReplaysErrorBody, list_replays_error_mapper
from ..errors.start_replay_error import StartReplayErrorBody, start_replay_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_replay_api import XAmzTargetAmazonEventBridgeReplayApiOrStr
from ..models.enums.x_amz_target_describe_replay import XAmzTargetDescribeReplayOrStr
from ..models.enums.x_amz_target_list_replays import XAmzTargetListReplaysOrStr
from ..models.enums.x_amz_target_start_replay import XAmzTargetStartReplayOrStr
from ..server.server import Server


class ReplayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplayApiWithRawResponse(client, server, auth)

    def cancel_replay(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified replay.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; IllegalStatusException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_replay(x_amz_target, request_options=request_options))

    def describe_replay(
        self, x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a replay. Use DescribeReplay to determine the progress of a running replay. A replay
        processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use
        StartReplay and specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are
        replayed from the first minute of that 20 minute range first. Then the events from the second minute are
        replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_replay(x_amz_target, request_options=request_options))

    def list_replays(
        self, x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_replays(x_amz_target, request_options=request_options))

    def start_replay(
        self, x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added
        to the archive. A replay processes events to replay based on the time in the event, and replays them using 1
        minute intervals. If you specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the
        events are replayed from the first minute of that 20 minute range first. Then the events from the second minute
        are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidEventPatternException; LimitExceededException;
                ResourceAlreadyExistsException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_replay(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReplayApiWithRawResponse:
        return self._with_raw_response


class AsyncReplayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplayApiWithRawResponse(client, server, auth)

    async def cancel_replay(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified replay.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; IllegalStatusException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_replay(x_amz_target, request_options=request_options))

    async def describe_replay(
        self, x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a replay. Use DescribeReplay to determine the progress of a running replay. A replay
        processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use
        StartReplay and specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are
        replayed from the first minute of that 20 minute range first. Then the events from the second minute are
        replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_replay(x_amz_target, request_options=request_options))

    async def list_replays(
        self, x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_replays(x_amz_target, request_options=request_options))

    async def start_replay(
        self, x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added
        to the archive. A replay processes events to replay based on the time in the event, and replays them using 1
        minute intervals. If you specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the
        events are replayed from the first minute of that 20 minute range first. Then the events from the second minute
        are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidEventPatternException; LimitExceededException;
                ResourceAlreadyExistsException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_replay(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncReplayApiWithRawResponse:
        return self._with_raw_response


class ReplayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_replay(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelReplayErrorBody]:
        """Cancels the specified replay.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelReplay"),
            headers=[
                param[XAmzTargetAmazonEventBridgeReplayApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_replay_error_mapper,
            request_options=request_options,
        )

    def describe_replay(
        self, x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeReplayErrorBody]:
        """Retrieves details about a replay. Use DescribeReplay to determine the progress of a running replay. A replay
        processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use
        StartReplay and specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are
        replayed from the first minute of that 20 minute range first. Then the events from the second minute are
        replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplay"),
            headers=[
                param[XAmzTargetDescribeReplayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replay_error_mapper,
            request_options=request_options,
        )

    def list_replays(
        self, x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListReplaysErrorBody]:
        """Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReplays"),
            headers=[
                param[XAmzTargetListReplaysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_replays_error_mapper,
            request_options=request_options,
        )

    def start_replay(
        self, x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplayErrorBody]:
        """Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added
        to the archive. A replay processes events to replay based on the time in the event, and replays them using 1
        minute intervals. If you specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the
        events are replayed from the first minute of that 20 minute range first. Then the events from the second minute
        are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplay"),
            headers=[
                param[XAmzTargetStartReplayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replay_error_mapper,
            request_options=request_options,
        )


class AsyncReplayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_replay(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeReplayApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelReplayErrorBody]:
        """Cancels the specified replay.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelReplay"),
            headers=[
                param[XAmzTargetAmazonEventBridgeReplayApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_replay_error_mapper,
            request_options=request_options,
        )

    async def describe_replay(
        self, x_amz_target: XAmzTargetDescribeReplayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeReplayErrorBody]:
        """Retrieves details about a replay. Use DescribeReplay to determine the progress of a running replay. A replay
        processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use
        StartReplay and specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the events are
        replayed from the first minute of that 20 minute range first. Then the events from the second minute are
        replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplay"),
            headers=[
                param[XAmzTargetDescribeReplayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replay_error_mapper,
            request_options=request_options,
        )

    async def list_replays(
        self, x_amz_target: XAmzTargetListReplaysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListReplaysErrorBody]:
        """Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay
        names. Filter parameters are exclusive.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReplays"),
            headers=[
                param[XAmzTargetListReplaysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_replays_error_mapper,
            request_options=request_options,
        )

    async def start_replay(
        self, x_amz_target: XAmzTargetStartReplayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartReplayErrorBody]:
        """Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added
        to the archive. A replay processes events to replay based on the time in the event, and replays them using 1
        minute intervals. If you specify an EventStartTime and an EventEndTime that covers a 20 minute time range, the
        events are replayed from the first minute of that 20 minute range first. Then the events from the second minute
        are replayed. You can use DescribeReplay to determine the progress of a replay. The value returned for
        EventLastReplayedTime indicates the time within the specified time range associated with the last event
        replayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplay"),
            headers=[
                param[XAmzTargetStartReplayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replay_error_mapper,
            request_options=request_options,
        )
