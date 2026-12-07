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
from ..errors.create_partner_event_source_error import (
    CreatePartnerEventSourceErrorBody,
    create_partner_event_source_error_mapper,
)
from ..errors.delete_partner_event_source_error import (
    DeletePartnerEventSourceErrorBody,
    delete_partner_event_source_error_mapper,
)
from ..errors.describe_partner_event_source_error import (
    DescribePartnerEventSourceErrorBody,
    describe_partner_event_source_error_mapper,
)
from ..errors.list_partner_event_sources_error import (
    ListPartnerEventSourcesErrorBody,
    list_partner_event_sources_error_mapper,
)
from ..models.enums.x_amz_target_amazon_event_bridge_partner_event_source_api import (
    XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr,
)
from ..models.enums.x_amz_target_delete_partner_event_source import XAmzTargetDeletePartnerEventSourceOrStr
from ..models.enums.x_amz_target_describe_partner_event_source import XAmzTargetDescribePartnerEventSourceOrStr
from ..models.enums.x_amz_target_list_partner_event_sources import XAmzTargetListPartnerEventSourcesOrStr
from ..server.server import Server


class PartnerEventSourceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PartnerEventSourceApiWithRawResponse(client, server, auth)

    def create_partner_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services
        customers. Each partner event source can be used by one Amazon Web Services account to create a matching partner
        event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each
        Amazon Web Services account that wants to receive those event types. A partner event source creates events based
        on resources within the SaaS partner's service or application. An Amazon Web Services account that creates a
        partner event bus that matches the partner event source can use that event bus to receive events from the
        partner, and then process them using Amazon Web Services Events rules and targets. Partner event source names
        follow this format: partner_name/event_namespace/event_name partner_name is determined during partner
        registration, and identifies the partner to Amazon Web Services customers. event_namespace is determined by the
        partner, and is a way for the partner to categorize their events. event_name is determined by the partner, and
        should uniquely identify an event-generating resource within the partner system. The event_name must be un

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; OperationDisabledException;
                ResourceAlreadyExistsException InternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_partner_event_source(x_amz_target, request_options=request_options)
        )

    def delete_partner_event_source(
        self,
        x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation is used by SaaS partners to delete a partner event source. This operation is not used by
        Amazon Web Services customers. When you delete an event source, the status of the corresponding partner event
        bus in the Amazon Web Services customer account becomes DELETED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException InternalException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_partner_event_source(x_amz_target, request_options=request_options)
        )

    def describe_partner_event_source(
        self,
        x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to list details about a partner event source that they have created.
        Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use
        DescribeEventSource to see details about a partner event source that is shared with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_partner_event_source(x_amz_target, request_options=request_options)
        )

    def list_partner_event_sources(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to list all the partner event source names that they have created.
        This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_partner_event_sources(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PartnerEventSourceApiWithRawResponse:
        return self._with_raw_response


class AsyncPartnerEventSourceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPartnerEventSourceApiWithRawResponse(client, server, auth)

    async def create_partner_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services
        customers. Each partner event source can be used by one Amazon Web Services account to create a matching partner
        event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each
        Amazon Web Services account that wants to receive those event types. A partner event source creates events based
        on resources within the SaaS partner's service or application. An Amazon Web Services account that creates a
        partner event bus that matches the partner event source can use that event bus to receive events from the
        partner, and then process them using Amazon Web Services Events rules and targets. Partner event source names
        follow this format: partner_name/event_namespace/event_name partner_name is determined during partner
        registration, and identifies the partner to Amazon Web Services customers. event_namespace is determined by the
        partner, and is a way for the partner to categorize their events. event_name is determined by the partner, and
        should uniquely identify an event-generating resource within the partner system. The event_name must be un

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; OperationDisabledException;
                ResourceAlreadyExistsException InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_partner_event_source(x_amz_target, request_options=request_options)
        )

    async def delete_partner_event_source(
        self,
        x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation is used by SaaS partners to delete a partner event source. This operation is not used by
        Amazon Web Services customers. When you delete an event source, the status of the corresponding partner event
        bus in the Amazon Web Services customer account becomes DELETED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException InternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_partner_event_source(x_amz_target, request_options=request_options)
        )

    async def describe_partner_event_source(
        self,
        x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to list details about a partner event source that they have created.
        Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use
        DescribeEventSource to see details about a partner event source that is shared with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_partner_event_source(x_amz_target, request_options=request_options)
        )

    async def list_partner_event_sources(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to list all the partner event source names that they have created.
        This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_partner_event_sources(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPartnerEventSourceApiWithRawResponse:
        return self._with_raw_response


class PartnerEventSourceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_partner_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePartnerEventSourceErrorBody]:
        """Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services
        customers. Each partner event source can be used by one Amazon Web Services account to create a matching partner
        event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each
        Amazon Web Services account that wants to receive those event types. A partner event source creates events based
        on resources within the SaaS partner's service or application. An Amazon Web Services account that creates a
        partner event bus that matches the partner event source can use that event bus to receive events from the
        partner, and then process them using Amazon Web Services Events rules and targets. Partner event source names
        follow this format: partner_name/event_namespace/event_name partner_name is determined during partner
        registration, and identifies the partner to Amazon Web Services customers. event_namespace is determined by the
        partner, and is a way for the partner to categorize their events. event_name is determined by the partner, and
        should uniquely identify an event-generating resource within the partner system. The event_name must be un

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePartnerEventSource"),
            headers=[
                param[XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_partner_event_source_error_mapper,
            request_options=request_options,
        )

    def delete_partner_event_source(
        self,
        x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePartnerEventSourceErrorBody]:
        """This operation is used by SaaS partners to delete a partner event source. This operation is not used by
        Amazon Web Services customers. When you delete an event source, the status of the corresponding partner event
        bus in the Amazon Web Services customer account becomes DELETED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePartnerEventSource"),
            headers=[
                param[XAmzTargetDeletePartnerEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_partner_event_source_error_mapper,
            request_options=request_options,
        )

    def describe_partner_event_source(
        self,
        x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePartnerEventSourceErrorBody]:
        """An SaaS partner can use this operation to list details about a partner event source that they have created.
        Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use
        DescribeEventSource to see details about a partner event source that is shared with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePartnerEventSource"),
            headers=[
                param[XAmzTargetDescribePartnerEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_partner_event_source_error_mapper,
            request_options=request_options,
        )

    def list_partner_event_sources(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPartnerEventSourcesErrorBody]:
        """An SaaS partner can use this operation to list all the partner event source names that they have created.
        This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerEventSources"),
            headers=[
                param[XAmzTargetListPartnerEventSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_partner_event_sources_error_mapper,
            request_options=request_options,
        )


class AsyncPartnerEventSourceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_partner_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePartnerEventSourceErrorBody]:
        """Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services
        customers. Each partner event source can be used by one Amazon Web Services account to create a matching partner
        event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each
        Amazon Web Services account that wants to receive those event types. A partner event source creates events based
        on resources within the SaaS partner's service or application. An Amazon Web Services account that creates a
        partner event bus that matches the partner event source can use that event bus to receive events from the
        partner, and then process them using Amazon Web Services Events rules and targets. Partner event source names
        follow this format: partner_name/event_namespace/event_name partner_name is determined during partner
        registration, and identifies the partner to Amazon Web Services customers. event_namespace is determined by the
        partner, and is a way for the partner to categorize their events. event_name is determined by the partner, and
        should uniquely identify an event-generating resource within the partner system. The event_name must be un

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePartnerEventSource"),
            headers=[
                param[XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_partner_event_source_error_mapper,
            request_options=request_options,
        )

    async def delete_partner_event_source(
        self,
        x_amz_target: XAmzTargetDeletePartnerEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePartnerEventSourceErrorBody]:
        """This operation is used by SaaS partners to delete a partner event source. This operation is not used by
        Amazon Web Services customers. When you delete an event source, the status of the corresponding partner event
        bus in the Amazon Web Services customer account becomes DELETED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePartnerEventSource"),
            headers=[
                param[XAmzTargetDeletePartnerEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_partner_event_source_error_mapper,
            request_options=request_options,
        )

    async def describe_partner_event_source(
        self,
        x_amz_target: XAmzTargetDescribePartnerEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePartnerEventSourceErrorBody]:
        """An SaaS partner can use this operation to list details about a partner event source that they have created.
        Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use
        DescribeEventSource to see details about a partner event source that is shared with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePartnerEventSource"),
            headers=[
                param[XAmzTargetDescribePartnerEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_partner_event_source_error_mapper,
            request_options=request_options,
        )

    async def list_partner_event_sources(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPartnerEventSourcesErrorBody]:
        """An SaaS partner can use this operation to list all the partner event source names that they have created.
        This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerEventSources"),
            headers=[
                param[XAmzTargetListPartnerEventSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_partner_event_sources_error_mapper,
            request_options=request_options,
        )
