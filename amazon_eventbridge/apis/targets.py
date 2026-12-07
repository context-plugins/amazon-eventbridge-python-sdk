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
from ..errors.list_targets_by_rule_error import ListTargetsByRuleErrorBody, list_targets_by_rule_error_mapper
from ..errors.put_targets_error import PutTargetsErrorBody, put_targets_error_mapper
from ..errors.remove_targets_error import RemoveTargetsErrorBody, remove_targets_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_targets_api import XAmzTargetAmazonEventBridgeTargetsApiOrStr
from ..models.enums.x_amz_target_put_targets import XAmzTargetPutTargetsOrStr
from ..models.enums.x_amz_target_remove_targets import XAmzTargetRemoveTargetsOrStr
from ..server.server import Server


class Targets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetsWithRawResponse(client, server, auth)

    def list_targets_by_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the targets assigned to the specified rule. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_targets_by_rule(x_amz_target, request_options=request_options))

    def put_targets(
        self, x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified targets to the specified rule, or updates the targets if they are already associated with
        the rule. Targets are the resources that are invoked when a rule is triggered. The maximum number of entries per
        request is 10. Each rule can have up to five (5) targets associated with it at one time. For a list of services
        you can configure as targets for events, see EventBridge targets in the Amazon EventBridge User Guide . Creating
        rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in
        targets are: Amazon EBS CreateSnapshot API call Amazon EC2 RebootInstances API call Amazon EC2 StopInstances API
        call Amazon EC2 TerminateInstances API call For some target types, PutTargets provides target-specific
        parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by
        using the KinesisParameters argument. To invoke a command on multiple EC2 instances with one rule, you can use
        the RunCommandParameters field. To be able to make API calls against the resources that you own, Amazon
        EventBridge needs the appropriate permissions: For Lambda and Amazon SNS resources, EventBridge relies o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; ManagedRuleException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_targets(x_amz_target, request_options=request_options))

    def remove_targets(
        self, x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified targets from the specified rule. When the rule is triggered, those targets are no
        longer be invoked. A successful execution of RemoveTargets doesn't guarantee all targets are removed from the
        rule, it means that the target(s) listed in the request are removed. When you remove a target, when the
        associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes
        to take effect. This action can partially fail if too many requests are made at the same time. If that happens,
        FailedEntryCount is non-zero in the response and each entry in FailedEntries provides the ID of the failed
        target and the error code. The maximum number of entries per request is 10.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_targets(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TargetsWithRawResponse:
        return self._with_raw_response


class AsyncTargets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetsWithRawResponse(client, server, auth)

    async def list_targets_by_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the targets assigned to the specified rule. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_targets_by_rule(x_amz_target, request_options=request_options))

    async def put_targets(
        self, x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified targets to the specified rule, or updates the targets if they are already associated with
        the rule. Targets are the resources that are invoked when a rule is triggered. The maximum number of entries per
        request is 10. Each rule can have up to five (5) targets associated with it at one time. For a list of services
        you can configure as targets for events, see EventBridge targets in the Amazon EventBridge User Guide . Creating
        rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in
        targets are: Amazon EBS CreateSnapshot API call Amazon EC2 RebootInstances API call Amazon EC2 StopInstances API
        call Amazon EC2 TerminateInstances API call For some target types, PutTargets provides target-specific
        parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by
        using the KinesisParameters argument. To invoke a command on multiple EC2 instances with one rule, you can use
        the RunCommandParameters field. To be able to make API calls against the resources that you own, Amazon
        EventBridge needs the appropriate permissions: For Lambda and Amazon SNS resources, EventBridge relies o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException; ManagedRuleException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_targets(x_amz_target, request_options=request_options))

    async def remove_targets(
        self, x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified targets from the specified rule. When the rule is triggered, those targets are no
        longer be invoked. A successful execution of RemoveTargets doesn't guarantee all targets are removed from the
        rule, it means that the target(s) listed in the request are removed. When you remove a target, when the
        associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes
        to take effect. This action can partially fail if too many requests are made at the same time. If that happens,
        FailedEntryCount is non-zero in the response and each entry in FailedEntries provides the ID of the failed
        target and the error code. The maximum number of entries per request is 10.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_targets(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTargetsWithRawResponse:
        return self._with_raw_response


class TargetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_targets_by_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTargetsByRuleErrorBody]:
        """Lists the targets assigned to the specified rule. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTargetsByRule"),
            headers=[
                param[XAmzTargetAmazonEventBridgeTargetsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_targets_by_rule_error_mapper,
            request_options=request_options,
        )

    def put_targets(
        self, x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutTargetsErrorBody]:
        """Adds the specified targets to the specified rule, or updates the targets if they are already associated with
        the rule. Targets are the resources that are invoked when a rule is triggered. The maximum number of entries per
        request is 10. Each rule can have up to five (5) targets associated with it at one time. For a list of services
        you can configure as targets for events, see EventBridge targets in the Amazon EventBridge User Guide . Creating
        rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in
        targets are: Amazon EBS CreateSnapshot API call Amazon EC2 RebootInstances API call Amazon EC2 StopInstances API
        call Amazon EC2 TerminateInstances API call For some target types, PutTargets provides target-specific
        parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by
        using the KinesisParameters argument. To invoke a command on multiple EC2 instances with one rule, you can use
        the RunCommandParameters field. To be able to make API calls against the resources that you own, Amazon
        EventBridge needs the appropriate permissions: For Lambda and Amazon SNS resources, EventBridge relies o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutTargets"),
            headers=[
                param[XAmzTargetPutTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_targets_error_mapper,
            request_options=request_options,
        )

    def remove_targets(
        self, x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTargetsErrorBody]:
        """Removes the specified targets from the specified rule. When the rule is triggered, those targets are no
        longer be invoked. A successful execution of RemoveTargets doesn't guarantee all targets are removed from the
        rule, it means that the target(s) listed in the request are removed. When you remove a target, when the
        associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes
        to take effect. This action can partially fail if too many requests are made at the same time. If that happens,
        FailedEntryCount is non-zero in the response and each entry in FailedEntries provides the ID of the failed
        target and the error code. The maximum number of entries per request is 10.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTargets"),
            headers=[
                param[XAmzTargetRemoveTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_targets_error_mapper,
            request_options=request_options,
        )


class AsyncTargetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_targets_by_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeTargetsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTargetsByRuleErrorBody]:
        """Lists the targets assigned to the specified rule. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTargetsByRule"),
            headers=[
                param[XAmzTargetAmazonEventBridgeTargetsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_targets_by_rule_error_mapper,
            request_options=request_options,
        )

    async def put_targets(
        self, x_amz_target: XAmzTargetPutTargetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutTargetsErrorBody]:
        """Adds the specified targets to the specified rule, or updates the targets if they are already associated with
        the rule. Targets are the resources that are invoked when a rule is triggered. The maximum number of entries per
        request is 10. Each rule can have up to five (5) targets associated with it at one time. For a list of services
        you can configure as targets for events, see EventBridge targets in the Amazon EventBridge User Guide . Creating
        rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in
        targets are: Amazon EBS CreateSnapshot API call Amazon EC2 RebootInstances API call Amazon EC2 StopInstances API
        call Amazon EC2 TerminateInstances API call For some target types, PutTargets provides target-specific
        parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by
        using the KinesisParameters argument. To invoke a command on multiple EC2 instances with one rule, you can use
        the RunCommandParameters field. To be able to make API calls against the resources that you own, Amazon
        EventBridge needs the appropriate permissions: For Lambda and Amazon SNS resources, EventBridge relies o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutTargets"),
            headers=[
                param[XAmzTargetPutTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_targets_error_mapper,
            request_options=request_options,
        )

    async def remove_targets(
        self, x_amz_target: XAmzTargetRemoveTargetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTargetsErrorBody]:
        """Removes the specified targets from the specified rule. When the rule is triggered, those targets are no
        longer be invoked. A successful execution of RemoveTargets doesn't guarantee all targets are removed from the
        rule, it means that the target(s) listed in the request are removed. When you remove a target, when the
        associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes
        to take effect. This action can partially fail if too many requests are made at the same time. If that happens,
        FailedEntryCount is non-zero in the response and each entry in FailedEntries provides the ID of the failed
        target and the error code. The maximum number of entries per request is 10.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTargets"),
            headers=[
                param[XAmzTargetRemoveTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_targets_error_mapper,
            request_options=request_options,
        )
