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
from ..errors.create_api_destination_error import CreateApiDestinationErrorBody, create_api_destination_error_mapper
from ..errors.delete_api_destination_error import DeleteApiDestinationErrorBody, delete_api_destination_error_mapper
from ..errors.describe_api_destination_error import (
    DescribeApiDestinationErrorBody,
    describe_api_destination_error_mapper,
)
from ..errors.list_api_destinations_error import ListApiDestinationsErrorBody, list_api_destinations_error_mapper
from ..errors.update_api_destination_error import UpdateApiDestinationErrorBody, update_api_destination_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_api_destination import XAmzTargetDeleteApiDestinationOrStr
from ..models.enums.x_amz_target_describe_api_destination import XAmzTargetDescribeApiDestinationOrStr
from ..models.enums.x_amz_target_list_api_destinations import XAmzTargetListApiDestinationsOrStr
from ..models.enums.x_amz_target_update_api_destination import XAmzTargetUpdateApiDestinationOrStr
from ..server.server import Server


class ApiDestinationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApiDestinationApiWithRawResponse(client, server, auth)

    def create_api_destination(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. API
        destinations do not support private destinations, such as interface VPC endpoints. For more information, see API
        destinations in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_api_destination(x_amz_target, request_options=request_options))

    def delete_api_destination(
        self, x_amz_target: XAmzTargetDeleteApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_api_destination(x_amz_target, request_options=request_options))

    def describe_api_destination(
        self,
        x_amz_target: XAmzTargetDescribeApiDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_api_destination(x_amz_target, request_options=request_options))

    def list_api_destinations(
        self, x_amz_target: XAmzTargetListApiDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of API destination in the account in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_api_destinations(x_amz_target, request_options=request_options))

    def update_api_destination(
        self, x_amz_target: XAmzTargetUpdateApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_api_destination(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ApiDestinationApiWithRawResponse:
        return self._with_raw_response


class AsyncApiDestinationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApiDestinationApiWithRawResponse(client, server, auth)

    async def create_api_destination(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. API
        destinations do not support private destinations, such as interface VPC endpoints. For more information, see API
        destinations in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_api_destination(x_amz_target, request_options=request_options)
        )

    async def delete_api_destination(
        self,
        x_amz_target: XAmzTargetDeleteApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_api_destination(x_amz_target, request_options=request_options)
        )

    async def describe_api_destination(
        self,
        x_amz_target: XAmzTargetDescribeApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_api_destination(x_amz_target, request_options=request_options)
        )

    async def list_api_destinations(
        self,
        x_amz_target: XAmzTargetListApiDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of API destination in the account in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_api_destinations(x_amz_target, request_options=request_options)
        )

    async def update_api_destination(
        self,
        x_amz_target: XAmzTargetUpdateApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_api_destination(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApiDestinationApiWithRawResponse:
        return self._with_raw_response


class ApiDestinationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_api_destination(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateApiDestinationErrorBody]:
        """Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. API
        destinations do not support private destinations, such as interface VPC endpoints. For more information, see API
        destinations in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApiDestination"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_api_destination_error_mapper,
            request_options=request_options,
        )

    def delete_api_destination(
        self, x_amz_target: XAmzTargetDeleteApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiDestinationErrorBody]:
        """Deletes the specified API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApiDestination"),
            headers=[
                param[XAmzTargetDeleteApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_api_destination_error_mapper,
            request_options=request_options,
        )

    def describe_api_destination(
        self,
        x_amz_target: XAmzTargetDescribeApiDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApiDestinationErrorBody]:
        """Retrieves details about an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApiDestination"),
            headers=[
                param[XAmzTargetDescribeApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_api_destination_error_mapper,
            request_options=request_options,
        )

    def list_api_destinations(
        self, x_amz_target: XAmzTargetListApiDestinationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApiDestinationsErrorBody]:
        """Retrieves a list of API destination in the account in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApiDestinations"),
            headers=[
                param[XAmzTargetListApiDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_api_destinations_error_mapper,
            request_options=request_options,
        )

    def update_api_destination(
        self, x_amz_target: XAmzTargetUpdateApiDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateApiDestinationErrorBody]:
        """Updates an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApiDestination"),
            headers=[
                param[XAmzTargetUpdateApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_api_destination_error_mapper,
            request_options=request_options,
        )


class AsyncApiDestinationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_api_destination(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateApiDestinationErrorBody]:
        """Creates an API destination, which is an HTTP invocation endpoint configured as a target for events. API
        destinations do not support private destinations, such as interface VPC endpoints. For more information, see API
        destinations in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApiDestination"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_api_destination_error_mapper,
            request_options=request_options,
        )

    async def delete_api_destination(
        self,
        x_amz_target: XAmzTargetDeleteApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApiDestinationErrorBody]:
        """Deletes the specified API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApiDestination"),
            headers=[
                param[XAmzTargetDeleteApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_api_destination_error_mapper,
            request_options=request_options,
        )

    async def describe_api_destination(
        self,
        x_amz_target: XAmzTargetDescribeApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApiDestinationErrorBody]:
        """Retrieves details about an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApiDestination"),
            headers=[
                param[XAmzTargetDescribeApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_api_destination_error_mapper,
            request_options=request_options,
        )

    async def list_api_destinations(
        self,
        x_amz_target: XAmzTargetListApiDestinationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApiDestinationsErrorBody]:
        """Retrieves a list of API destination in the account in the current Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApiDestinations"),
            headers=[
                param[XAmzTargetListApiDestinationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_api_destinations_error_mapper,
            request_options=request_options,
        )

    async def update_api_destination(
        self,
        x_amz_target: XAmzTargetUpdateApiDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApiDestinationErrorBody]:
        """Updates an API destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApiDestination"),
            headers=[
                param[XAmzTargetUpdateApiDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_api_destination_error_mapper,
            request_options=request_options,
        )
