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
from ..errors.activate_event_source_error import ActivateEventSourceErrorBody, activate_event_source_error_mapper
from ..errors.deactivate_event_source_error import DeactivateEventSourceErrorBody, deactivate_event_source_error_mapper
from ..errors.deauthorize_connection_error import DeauthorizeConnectionErrorBody, deauthorize_connection_error_mapper
from ..errors.describe_event_source_error import DescribeEventSourceErrorBody, describe_event_source_error_mapper
from ..errors.list_event_sources_error import ListEventSourcesErrorBody, list_event_sources_error_mapper
from ..errors.list_partner_event_source_accounts_error import (
    ListPartnerEventSourceAccountsErrorBody,
    list_partner_event_source_accounts_error_mapper,
)
from ..errors.list_rule_names_by_target_error import (
    ListRuleNamesByTargetErrorBody,
    list_rule_names_by_target_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_partner_events_error import PutPartnerEventsErrorBody, put_partner_events_error_mapper
from ..errors.put_permission_error import PutPermissionErrorBody, put_permission_error_mapper
from ..errors.remove_permission_error import RemovePermissionErrorBody, remove_permission_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.test_event_pattern_error import TestEventPatternErrorBody, test_event_pattern_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_amazon_event_bridge_operations_api import XAmzTargetAmazonEventBridgeOperationsApiOrStr
from ..models.enums.x_amz_target_deactivate_event_source import XAmzTargetDeactivateEventSourceOrStr
from ..models.enums.x_amz_target_deauthorize_connection import XAmzTargetDeauthorizeConnectionOrStr
from ..models.enums.x_amz_target_describe_event_source import XAmzTargetDescribeEventSourceOrStr
from ..models.enums.x_amz_target_list_event_sources import XAmzTargetListEventSourcesOrStr
from ..models.enums.x_amz_target_list_partner_event_source_accounts import XAmzTargetListPartnerEventSourceAccountsOrStr
from ..models.enums.x_amz_target_list_rule_names_by_target import XAmzTargetListRuleNamesByTargetOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_put_partner_events import XAmzTargetPutPartnerEventsOrStr
from ..models.enums.x_amz_target_put_permission import XAmzTargetPutPermissionOrStr
from ..models.enums.x_amz_target_remove_permission import XAmzTargetRemovePermissionOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_test_event_pattern import XAmzTargetTestEventPatternOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def activate_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a partner event source that has been deactivated. Once activated, your matching event bus will
        start receiving events from the event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; OperationDisabledException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.activate_event_source(x_amz_target, request_options=request_options))

    def deactivate_event_source(
        self, x_amz_target: XAmzTargetDeactivateEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can use this operation to temporarily stop receiving events from the specified partner event source. The
        matching event bus is not deleted. When you deactivate a partner event source, the source goes into PENDING
        state. If it remains in PENDING state for more than two weeks, it is deleted. To activate a deactivated partner
        event source, use ActivateEventSource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; OperationDisabledException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_event_source(x_amz_target, request_options=request_options))

    def deauthorize_connection(
        self, x_amz_target: XAmzTargetDeauthorizeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes all authorization parameters from the connection. This lets you remove the secret from the connection
        so you can reuse it without having to create a new connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ResourceNotFoundException InternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.deauthorize_connection(x_amz_target, request_options=request_options))

    def describe_event_source(
        self, x_amz_target: XAmzTargetDescribeEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This operation lists details about a partner event source that is shared with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException; ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_source(x_amz_target, request_options=request_options))

    def list_event_sources(
        self, x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can use this to see all the partner event sources that have been shared with your Amazon Web Services
        account. For more information about partner event sources, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_event_sources(x_amz_target, request_options=request_options))

    def list_partner_event_source_accounts(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular
        partner event source name is associated with. This operation is not used by Amazon Web Services customers.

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
            self._with_raw_response.list_partner_event_source_accounts(x_amz_target, request_options=request_options)
        )

    def list_rule_names_by_target(
        self, x_amz_target: XAmzTargetListRuleNamesByTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a
        specific target in your account. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rule_names_by_target(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be
        tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def put_partner_events(
        self, x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services
        customers do not use this operation. For information on calculating event batch size, see Calculating
        EventBridge PutEvents event entry size in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_partner_events(x_amz_target, request_options=request_options))

    def put_permission(
        self, x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Running PutPermission permits the specified Amazon Web Services account or Amazon Web Services organization
        to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events
        arriving to an event bus in your account. For another account to send events to your account, that external
        account must have an EventBridge rule with your account's event bus as a target. To enable multiple Amazon Web
        Services accounts to put events to your event bus, run PutPermission once for each of these accounts. Or, if all
        the accounts are members of the same Amazon Web Services organization, you can run PutPermission once specifying
        Principal as "*" and specifying the Amazon Web Services organization ID in Condition, to grant permissions to
        all accounts in that organization. If you grant permissions using an organization, then accounts in that
        organization must specify a RoleArn with proper permissions when they use PutTarget to add your account's event
        bus as a target. For more information, see Sending and Receiving Events Between Amazon Web Services Accounts in
        the Amazon EventBridge User Guide. The permission policy on the event bus cannot exceed 10 KB i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException; PolicyLengthExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_permission(x_amz_target, request_options=request_options))

    def remove_permission(
        self, x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Revokes the permission of another Amazon Web Services account to be able to put events to the specified event
        bus. Specify the account to revoke by the StatementId value that you associated with the account when you
        granted it permission with PutPermission. You can find the StatementId by using DescribeEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_permission(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize
        and categorize your resources. You can also use them to scope user permissions by granting a user permission to
        access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.
        Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of
        characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag
        key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is
        already associated with the resource, the new tag value that you specify replaces the previous value for that
        tag. You can associate as many as 50 tags with a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def test_event_pattern(
        self, x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Tests whether the specified event pattern matches the provided event. Most services in Amazon Web Services
        treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in
        event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they
        match the ARN syntax in the event you want to match.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidEventPatternException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.test_event_pattern(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event
        buses can be tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def activate_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a partner event source that has been deactivated. Once activated, your matching event bus will
        start receiving events from the event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; OperationDisabledException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activate_event_source(x_amz_target, request_options=request_options)
        )

    async def deactivate_event_source(
        self,
        x_amz_target: XAmzTargetDeactivateEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can use this operation to temporarily stop receiving events from the specified partner event source. The
        matching event bus is not deleted. When you deactivate a partner event source, the source goes into PENDING
        state. If it remains in PENDING state for more than two weeks, it is deleted. To activate a deactivated partner
        event source, use ActivateEventSource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidStateException; OperationDisabledException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deactivate_event_source(x_amz_target, request_options=request_options)
        )

    async def deauthorize_connection(
        self,
        x_amz_target: XAmzTargetDeauthorizeConnectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes all authorization parameters from the connection. This lets you remove the secret from the connection
        so you can reuse it without having to create a new connection.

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
            await self._with_raw_response.deauthorize_connection(x_amz_target, request_options=request_options)
        )

    async def describe_event_source(
        self,
        x_amz_target: XAmzTargetDescribeEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation lists details about a partner event source that is shared with your account.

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
            await self._with_raw_response.describe_event_source(x_amz_target, request_options=request_options)
        )

    async def list_event_sources(
        self, x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """You can use this to see all the partner event sources that have been shared with your Amazon Web Services
        account. For more information about partner event sources, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_event_sources(x_amz_target, request_options=request_options))

    async def list_partner_event_source_accounts(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular
        partner event source name is associated with. This operation is not used by Amazon Web Services customers.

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
            await self._with_raw_response.list_partner_event_source_accounts(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_rule_names_by_target(
        self,
        x_amz_target: XAmzTargetListRuleNamesByTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a
        specific target in your account. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_rule_names_by_target(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be
        tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def put_partner_events(
        self, x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services
        customers do not use this operation. For information on calculating event batch size, see Calculating
        EventBridge PutEvents event entry size in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException OperationDisabledException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_partner_events(x_amz_target, request_options=request_options))

    async def put_permission(
        self, x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Running PutPermission permits the specified Amazon Web Services account or Amazon Web Services organization
        to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events
        arriving to an event bus in your account. For another account to send events to your account, that external
        account must have an EventBridge rule with your account's event bus as a target. To enable multiple Amazon Web
        Services accounts to put events to your event bus, run PutPermission once for each of these accounts. Or, if all
        the accounts are members of the same Amazon Web Services organization, you can run PutPermission once specifying
        Principal as "*" and specifying the Amazon Web Services organization ID in Condition, to grant permissions to
        all accounts in that organization. If you grant permissions using an organization, then accounts in that
        organization must specify a RoleArn with proper permissions when they use PutTarget to add your account's event
        bus as a target. For more information, see Sending and Receiving Events Between Amazon Web Services Accounts in
        the Amazon EventBridge User Guide. The permission policy on the event bus cannot exceed 10 KB i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException; PolicyLengthExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_permission(x_amz_target, request_options=request_options))

    async def remove_permission(
        self, x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Revokes the permission of another Amazon Web Services account to be able to put events to the specified event
        bus. Specify the account to revoke by the StatementId value that you associated with the account when you
        granted it permission with PutPermission. You can find the StatementId by using DescribeEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; OperationDisabledException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_permission(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize
        and categorize your resources. You can also use them to scope user permissions by granting a user permission to
        access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.
        Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of
        characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag
        key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is
        already associated with the resource, the new tag value that you specify replaces the previous value for that
        tag. You can associate as many as 50 tags with a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def test_event_pattern(
        self, x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Tests whether the specified event pattern matches the provided event. Most services in Amazon Web Services
        treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in
        event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they
        match the ARN syntax in the event you want to match.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidEventPatternException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.test_event_pattern(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event
        buses can be tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ManagedRuleException; ResourceNotFoundException InternalException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateEventSourceErrorBody]:
        """Activates a partner event source that has been deactivated. Once activated, your matching event bus will
        start receiving events from the event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivateEventSource"),
            headers=[
                param[XAmzTargetAmazonEventBridgeOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=activate_event_source_error_mapper,
            request_options=request_options,
        )

    def deactivate_event_source(
        self, x_amz_target: XAmzTargetDeactivateEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeactivateEventSourceErrorBody]:
        """You can use this operation to temporarily stop receiving events from the specified partner event source. The
        matching event bus is not deleted. When you deactivate a partner event source, the source goes into PENDING
        state. If it remains in PENDING state for more than two weeks, it is deleted. To activate a deactivated partner
        event source, use ActivateEventSource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivateEventSource"),
            headers=[
                param[XAmzTargetDeactivateEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_event_source_error_mapper,
            request_options=request_options,
        )

    def deauthorize_connection(
        self, x_amz_target: XAmzTargetDeauthorizeConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeauthorizeConnectionErrorBody]:
        """Removes all authorization parameters from the connection. This lets you remove the secret from the connection
        so you can reuse it without having to create a new connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeauthorizeConnection"),
            headers=[
                param[XAmzTargetDeauthorizeConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deauthorize_connection_error_mapper,
            request_options=request_options,
        )

    def describe_event_source(
        self, x_amz_target: XAmzTargetDescribeEventSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventSourceErrorBody]:
        """This operation lists details about a partner event source that is shared with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventSource"),
            headers=[
                param[XAmzTargetDescribeEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_source_error_mapper,
            request_options=request_options,
        )

    def list_event_sources(
        self, x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEventSourcesErrorBody]:
        """You can use this to see all the partner event sources that have been shared with your Amazon Web Services
        account. For more information about partner event sources, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventSources"),
            headers=[
                param[XAmzTargetListEventSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_event_sources_error_mapper,
            request_options=request_options,
        )

    def list_partner_event_source_accounts(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPartnerEventSourceAccountsErrorBody]:
        """An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular
        partner event source name is associated with. This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerEventSourceAccounts"),
            headers=[
                param[XAmzTargetListPartnerEventSourceAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_partner_event_source_accounts_error_mapper,
            request_options=request_options,
        )

    def list_rule_names_by_target(
        self, x_amz_target: XAmzTargetListRuleNamesByTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleNamesByTargetErrorBody]:
        """Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a
        specific target in your account. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleNamesByTarget"),
            headers=[
                param[XAmzTargetListRuleNamesByTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rule_names_by_target_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be
        tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_partner_events(
        self, x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPartnerEventsErrorBody]:
        """This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services
        customers do not use this operation. For information on calculating event batch size, see Calculating
        EventBridge PutEvents event entry size in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPartnerEvents"),
            headers=[
                param[XAmzTargetPutPartnerEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_partner_events_error_mapper,
            request_options=request_options,
        )

    def put_permission(
        self, x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPermissionErrorBody]:
        """Running PutPermission permits the specified Amazon Web Services account or Amazon Web Services organization
        to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events
        arriving to an event bus in your account. For another account to send events to your account, that external
        account must have an EventBridge rule with your account's event bus as a target. To enable multiple Amazon Web
        Services accounts to put events to your event bus, run PutPermission once for each of these accounts. Or, if all
        the accounts are members of the same Amazon Web Services organization, you can run PutPermission once specifying
        Principal as "*" and specifying the Amazon Web Services organization ID in Condition, to grant permissions to
        all accounts in that organization. If you grant permissions using an organization, then accounts in that
        organization must specify a RoleArn with proper permissions when they use PutTarget to add your account's event
        bus as a target. For more information, see Sending and Receiving Events Between Amazon Web Services Accounts in
        the Amazon EventBridge User Guide. The permission policy on the event bus cannot exceed 10 KB i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPermission"),
            headers=[
                param[XAmzTargetPutPermissionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_permission_error_mapper,
            request_options=request_options,
        )

    def remove_permission(
        self, x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemovePermissionErrorBody]:
        """Revokes the permission of another Amazon Web Services account to be able to put events to the specified event
        bus. Specify the account to revoke by the StatementId value that you associated with the account when you
        granted it permission with PutPermission. You can find the StatementId by using DescribeEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemovePermission"),
            headers=[
                param[XAmzTargetRemovePermissionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_permission_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize
        and categorize your resources. You can also use them to scope user permissions by granting a user permission to
        access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.
        Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of
        characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag
        key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is
        already associated with the resource, the new tag value that you specify replaces the previous value for that
        tag. You can associate as many as 50 tags with a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def test_event_pattern(
        self, x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestEventPatternErrorBody]:
        """Tests whether the specified event pattern matches the provided event. Most services in Amazon Web Services
        treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in
        event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they
        match the ARN syntax in the event you want to match.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestEventPattern"),
            headers=[
                param[XAmzTargetTestEventPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_event_pattern_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event
        buses can be tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_event_source(
        self,
        x_amz_target: XAmzTargetAmazonEventBridgeOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateEventSourceErrorBody]:
        """Activates a partner event source that has been deactivated. Once activated, your matching event bus will
        start receiving events from the event source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivateEventSource"),
            headers=[
                param[XAmzTargetAmazonEventBridgeOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=activate_event_source_error_mapper,
            request_options=request_options,
        )

    async def deactivate_event_source(
        self,
        x_amz_target: XAmzTargetDeactivateEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateEventSourceErrorBody]:
        """You can use this operation to temporarily stop receiving events from the specified partner event source. The
        matching event bus is not deleted. When you deactivate a partner event source, the source goes into PENDING
        state. If it remains in PENDING state for more than two weeks, it is deleted. To activate a deactivated partner
        event source, use ActivateEventSource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivateEventSource"),
            headers=[
                param[XAmzTargetDeactivateEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_event_source_error_mapper,
            request_options=request_options,
        )

    async def deauthorize_connection(
        self,
        x_amz_target: XAmzTargetDeauthorizeConnectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeauthorizeConnectionErrorBody]:
        """Removes all authorization parameters from the connection. This lets you remove the secret from the connection
        so you can reuse it without having to create a new connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeauthorizeConnection"),
            headers=[
                param[XAmzTargetDeauthorizeConnectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deauthorize_connection_error_mapper,
            request_options=request_options,
        )

    async def describe_event_source(
        self,
        x_amz_target: XAmzTargetDescribeEventSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventSourceErrorBody]:
        """This operation lists details about a partner event source that is shared with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEventSource"),
            headers=[
                param[XAmzTargetDescribeEventSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_source_error_mapper,
            request_options=request_options,
        )

    async def list_event_sources(
        self, x_amz_target: XAmzTargetListEventSourcesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEventSourcesErrorBody]:
        """You can use this to see all the partner event sources that have been shared with your Amazon Web Services
        account. For more information about partner event sources, see CreateEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventSources"),
            headers=[
                param[XAmzTargetListEventSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_event_sources_error_mapper,
            request_options=request_options,
        )

    async def list_partner_event_source_accounts(
        self,
        x_amz_target: XAmzTargetListPartnerEventSourceAccountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPartnerEventSourceAccountsErrorBody]:
        """An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular
        partner event source name is associated with. This operation is not used by Amazon Web Services customers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPartnerEventSourceAccounts"),
            headers=[
                param[XAmzTargetListPartnerEventSourceAccountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_partner_event_source_accounts_error_mapper,
            request_options=request_options,
        )

    async def list_rule_names_by_target(
        self,
        x_amz_target: XAmzTargetListRuleNamesByTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRuleNamesByTargetErrorBody]:
        """Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a
        specific target in your account. The maximum number of results per page for requests is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleNamesByTarget"),
            headers=[
                param[XAmzTargetListRuleNamesByTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rule_names_by_target_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be
        tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_partner_events(
        self, x_amz_target: XAmzTargetPutPartnerEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPartnerEventsErrorBody]:
        """This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services
        customers do not use this operation. For information on calculating event batch size, see Calculating
        EventBridge PutEvents event entry size in the EventBridge User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPartnerEvents"),
            headers=[
                param[XAmzTargetPutPartnerEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_partner_events_error_mapper,
            request_options=request_options,
        )

    async def put_permission(
        self, x_amz_target: XAmzTargetPutPermissionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPermissionErrorBody]:
        """Running PutPermission permits the specified Amazon Web Services account or Amazon Web Services organization
        to put events to the specified event bus. Amazon EventBridge rules in your account are triggered by these events
        arriving to an event bus in your account. For another account to send events to your account, that external
        account must have an EventBridge rule with your account's event bus as a target. To enable multiple Amazon Web
        Services accounts to put events to your event bus, run PutPermission once for each of these accounts. Or, if all
        the accounts are members of the same Amazon Web Services organization, you can run PutPermission once specifying
        Principal as "*" and specifying the Amazon Web Services organization ID in Condition, to grant permissions to
        all accounts in that organization. If you grant permissions using an organization, then accounts in that
        organization must specify a RoleArn with proper permissions when they use PutTarget to add your account's event
        bus as a target. For more information, see Sending and Receiving Events Between Amazon Web Services Accounts in
        the Amazon EventBridge User Guide. The permission policy on the event bus cannot exceed 10 KB i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPermission"),
            headers=[
                param[XAmzTargetPutPermissionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_permission_error_mapper,
            request_options=request_options,
        )

    async def remove_permission(
        self, x_amz_target: XAmzTargetRemovePermissionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemovePermissionErrorBody]:
        """Revokes the permission of another Amazon Web Services account to be able to put events to the specified event
        bus. Specify the account to revoke by the StatementId value that you associated with the account when you
        granted it permission with PutPermission. You can find the StatementId by using DescribeEventBus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemovePermission"),
            headers=[
                param[XAmzTargetRemovePermissionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_permission_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize
        and categorize your resources. You can also use them to scope user permissions by granting a user permission to
        access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.
        Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of
        characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag
        key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is
        already associated with the resource, the new tag value that you specify replaces the previous value for that
        tag. You can associate as many as 50 tags with a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def test_event_pattern(
        self, x_amz_target: XAmzTargetTestEventPatternOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TestEventPatternErrorBody]:
        """Tests whether the specified event pattern matches the provided event. Most services in Amazon Web Services
        treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in
        event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they
        match the ARN syntax in the event you want to match.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestEventPattern"),
            headers=[
                param[XAmzTargetTestEventPatternOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_event_pattern_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event
        buses can be tagged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
