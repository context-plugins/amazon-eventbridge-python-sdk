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
from ..errors.delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from ..errors.describe_rule_error import DescribeRuleErrorBody, describe_rule_error_mapper
from ..errors.disable_rule_error import DisableRuleErrorBody, disable_rule_error_mapper
from ..errors.enable_rule_error import EnableRuleErrorBody, enable_rule_error_mapper
from ..errors.list_rules_error import ListRulesErrorBody, list_rules_error_mapper
from ..errors.put_rule_error import PutRuleErrorBody, put_rule_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_rules_api import XAmzTargetAmazonEventBridgeRulesApiOrStr
from ..models.enums.x_amz_target_describe_rule import XAmzTargetDescribeRuleOrStr
from ..models.enums.x_amz_target_disable_rule import XAmzTargetDisableRuleOrStr
from ..models.enums.x_amz_target_enable_rule import XAmzTargetEnableRuleOrStr
from ..models.enums.x_amz_target_list_rules import XAmzTargetListRulesOrStr
from ..models.enums.x_amz_target_put_rule import XAmzTargetPutRuleOrStr
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def delete_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified rule. Before you can delete the rule, you must remove all targets, using RemoveTargets.
        When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of
        time for changes to take effect. If you call delete rule multiple times for the same rule, all calls will
        succeed. When you call delete rule for a non-existent custom eventbus, ResourceNotFoundException is returned.
        Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules
        are created by those other Amazon Web Services services to support functionality in those services. You can
        delete these rules using the Force option, but you should do so only if you are sure the other service is not
        still using that rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rule(x_amz_target, request_options=request_options))

    def describe_rule(
        self, x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified rule. DescribeRule does not list the targets of a rule. To see the targets associated
        with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_rule(x_amz_target, request_options=request_options))

    def disable_rule(
        self, x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a
        schedule expression. When you disable a rule, incoming events might continue to match to the disabled rule.
        Allow a short period of time for changes to take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_rule(x_amz_target, request_options=request_options))

    def enable_rule(
        self, x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables the specified rule. If the rule does not exist, the operation fails. When you enable a rule, incoming
        events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to
        take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_rule(x_amz_target, request_options=request_options))

    def list_rules(
        self, x_amz_target: XAmzTargetListRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match
        to the rule names. The maximum number of results per page for requests is 100. ListRules does not list the
        targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rules(x_amz_target, request_options=request_options))

    def put_rule(
        self, x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can
        disable a rule using DisableRule. A single rule watches for events from a single event bus. Events generated by
        Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services
        or applications go to the matching partner event bus. If you have custom applications or services, you can
        specify whether their events go to your default event bus or a custom event bus that you have created. For more
        information, see CreateEventBus. If you are updating an existing rule, the rule is replaced with what you
        specify in this PutRule command. If you omit arguments in PutRule, the old values for those arguments are not
        kept. Instead, they are replaced with null values. When you create or update a rule, incoming events might not
        immediately start matching to new or updated rules. Allow a short period of time for changes to take effect. A
        rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a
        matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ManagedRuleException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def delete_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified rule. Before you can delete the rule, you must remove all targets, using RemoveTargets.
        When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of
        time for changes to take effect. If you call delete rule multiple times for the same rule, all calls will
        succeed. When you call delete rule for a non-existent custom eventbus, ResourceNotFoundException is returned.
        Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules
        are created by those other Amazon Web Services services to support functionality in those services. You can
        delete these rules using the Force option, but you should do so only if you are sure the other service is not
        still using that rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rule(x_amz_target, request_options=request_options))

    async def describe_rule(
        self, x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified rule. DescribeRule does not list the targets of a rule. To see the targets associated
        with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_rule(x_amz_target, request_options=request_options))

    async def disable_rule(
        self, x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a
        schedule expression. When you disable a rule, incoming events might continue to match to the disabled rule.
        Allow a short period of time for changes to take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_rule(x_amz_target, request_options=request_options))

    async def enable_rule(
        self, x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables the specified rule. If the rule does not exist, the operation fails. When you enable a rule, incoming
        events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to
        take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_rule(x_amz_target, request_options=request_options))

    async def list_rules(
        self, x_amz_target: XAmzTargetListRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match
        to the rule names. The maximum number of results per page for requests is 100. ListRules does not list the
        targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rules(x_amz_target, request_options=request_options))

    async def put_rule(
        self, x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can
        disable a rule using DisableRule. A single rule watches for events from a single event bus. Events generated by
        Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services
        or applications go to the matching partner event bus. If you have custom applications or services, you can
        specify whether their events go to your default event bus or a custom event bus that you have created. For more
        information, see CreateEventBus. If you are updating an existing rule, the rule is replaced with what you
        specify in this PutRule command. If you omit arguments in PutRule, the old values for those arguments are not
        kept. Instead, they are replaced with null values. When you create or update a rule, incoming events might not
        immediately start matching to new or updated rules. Allow a short period of time for changes to take effect. A
        rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a
        matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEventPatternException; LimitExceededException;
                ManagedRuleException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_rule(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the specified rule. Before you can delete the rule, you must remove all targets, using RemoveTargets.
        When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of
        time for changes to take effect. If you call delete rule multiple times for the same rule, all calls will
        succeed. When you call delete rule for a non-existent custom eventbus, ResourceNotFoundException is returned.
        Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules
        are created by those other Amazon Web Services services to support functionality in those services. You can
        delete these rules using the Force option, but you should do so only if you are sure the other service is not
        still using that rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRule"),
            headers=[
                param[XAmzTargetAmazonEventBridgeRulesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    def describe_rule(
        self, x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRuleErrorBody]:
        """Describes the specified rule. DescribeRule does not list the targets of a rule. To see the targets associated
        with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRule"),
            headers=[
                param[XAmzTargetDescribeRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rule_error_mapper,
            request_options=request_options,
        )

    def disable_rule(
        self, x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableRuleErrorBody]:
        """Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a
        schedule expression. When you disable a rule, incoming events might continue to match to the disabled rule.
        Allow a short period of time for changes to take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableRule"),
            headers=[
                param[XAmzTargetDisableRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_rule_error_mapper,
            request_options=request_options,
        )

    def enable_rule(
        self, x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableRuleErrorBody]:
        """Enables the specified rule. If the rule does not exist, the operation fails. When you enable a rule, incoming
        events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to
        take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableRule"),
            headers=[
                param[XAmzTargetEnableRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_rule_error_mapper,
            request_options=request_options,
        )

    def list_rules(
        self, x_amz_target: XAmzTargetListRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRulesErrorBody]:
        """Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match
        to the rule names. The maximum number of results per page for requests is 100. ListRules does not list the
        targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRules"),
            headers=[
                param[XAmzTargetListRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    def put_rule(
        self, x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRuleErrorBody]:
        """Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can
        disable a rule using DisableRule. A single rule watches for events from a single event bus. Events generated by
        Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services
        or applications go to the matching partner event bus. If you have custom applications or services, you can
        specify whether their events go to your default event bus or a custom event bus that you have created. For more
        information, see CreateEventBus. If you are updating an existing rule, the rule is replaced with what you
        specify in this PutRule command. If you omit arguments in PutRule, the old values for those arguments are not
        kept. Instead, they are replaced with null values. When you create or update a rule, incoming events might not
        immediately start matching to new or updated rules. Allow a short period of time for changes to take effect. A
        rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a
        matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRule"),
            headers=[
                param[XAmzTargetPutRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_rule(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeRulesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the specified rule. Before you can delete the rule, you must remove all targets, using RemoveTargets.
        When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of
        time for changes to take effect. If you call delete rule multiple times for the same rule, all calls will
        succeed. When you call delete rule for a non-existent custom eventbus, ResourceNotFoundException is returned.
        Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules
        are created by those other Amazon Web Services services to support functionality in those services. You can
        delete these rules using the Force option, but you should do so only if you are sure the other service is not
        still using that rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRule"),
            headers=[
                param[XAmzTargetAmazonEventBridgeRulesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_rule(
        self, x_amz_target: XAmzTargetDescribeRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRuleErrorBody]:
        """Describes the specified rule. DescribeRule does not list the targets of a rule. To see the targets associated
        with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRule"),
            headers=[
                param[XAmzTargetDescribeRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rule_error_mapper,
            request_options=request_options,
        )

    async def disable_rule(
        self, x_amz_target: XAmzTargetDisableRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableRuleErrorBody]:
        """Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a
        schedule expression. When you disable a rule, incoming events might continue to match to the disabled rule.
        Allow a short period of time for changes to take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableRule"),
            headers=[
                param[XAmzTargetDisableRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_rule_error_mapper,
            request_options=request_options,
        )

    async def enable_rule(
        self, x_amz_target: XAmzTargetEnableRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableRuleErrorBody]:
        """Enables the specified rule. If the rule does not exist, the operation fails. When you enable a rule, incoming
        events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to
        take effect.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableRule"),
            headers=[
                param[XAmzTargetEnableRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_rule_error_mapper,
            request_options=request_options,
        )

    async def list_rules(
        self, x_amz_target: XAmzTargetListRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRulesErrorBody]:
        """Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match
        to the rule names. The maximum number of results per page for requests is 100. ListRules does not list the
        targets of a rule. To see the targets associated with a rule, use ListTargetsByRule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRules"),
            headers=[
                param[XAmzTargetListRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rules_error_mapper,
            request_options=request_options,
        )

    async def put_rule(
        self, x_amz_target: XAmzTargetPutRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRuleErrorBody]:
        """Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can
        disable a rule using DisableRule. A single rule watches for events from a single event bus. Events generated by
        Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services
        or applications go to the matching partner event bus. If you have custom applications or services, you can
        specify whether their events go to your default event bus or a custom event bus that you have created. For more
        information, see CreateEventBus. If you are updating an existing rule, the rule is replaced with what you
        specify in this PutRule command. If you omit arguments in PutRule, the old values for those arguments are not
        kept. Instead, they are replaced with null values. When you create or update a rule, incoming events might not
        immediately start matching to new or updated rules. Allow a short period of time for changes to take effect. A
        rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a
        matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRule"),
            headers=[
                param[XAmzTargetPutRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_rule_error_mapper,
            request_options=request_options,
        )
