from . import enums
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .activate_event_source_request import ActivateEventSourceRequest, ActivateEventSourceRequestDict
from .api_destination import ApiDestination, ApiDestinationDict
from .app_sync_parameters import AppSyncParameters, AppSyncParametersDict
from .archive import Archive, ArchiveDict
from .aws_vpc_configuration import AwsVpcConfiguration, AwsVpcConfigurationDict
from .batch_array_properties import BatchArrayProperties, BatchArrayPropertiesDict
from .batch_parameters import BatchParameters, BatchParametersDict
from .batch_retry_strategy import BatchRetryStrategy, BatchRetryStrategyDict
from .cancel_replay_request import CancelReplayRequest, CancelReplayRequestDict
from .cancel_replay_response import CancelReplayResponse, CancelReplayResponseDict
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .concurrent_modification_exception import ConcurrentModificationException, ConcurrentModificationExceptionDict
from .concurrent_modification_exception_error import (
    ConcurrentModificationExceptionError,
    ConcurrentModificationExceptionErrorDict,
)
from .condition import Condition, ConditionDict
from .connection import Connection, ConnectionDict
from .connection_api_key_auth_response_parameters import (
    ConnectionApiKeyAuthResponseParameters,
    ConnectionApiKeyAuthResponseParametersDict,
)
from .connection_auth_response_parameters import ConnectionAuthResponseParameters, ConnectionAuthResponseParametersDict
from .connection_basic_auth_response_parameters import (
    ConnectionBasicAuthResponseParameters,
    ConnectionBasicAuthResponseParametersDict,
)
from .connection_body_parameter import ConnectionBodyParameter, ConnectionBodyParameterDict
from .connection_header_parameter import ConnectionHeaderParameter, ConnectionHeaderParameterDict
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .connection_o_auth_client_response_parameters import (
    ConnectionOAuthClientResponseParameters,
    ConnectionOAuthClientResponseParametersDict,
)
from .connection_o_auth_response_parameters import (
    ConnectionOAuthResponseParameters,
    ConnectionOAuthResponseParametersDict,
)
from .connection_query_string_parameter import ConnectionQueryStringParameter, ConnectionQueryStringParameterDict
from .connectivity_resource_configuration_arn import (
    ConnectivityResourceConfigurationArn,
    ConnectivityResourceConfigurationArnDict,
)
from .connectivity_resource_parameters import ConnectivityResourceParameters, ConnectivityResourceParametersDict
from .create_api_destination_request import CreateApiDestinationRequest, CreateApiDestinationRequestDict
from .create_api_destination_response import CreateApiDestinationResponse, CreateApiDestinationResponseDict
from .create_archive_request import CreateArchiveRequest, CreateArchiveRequestDict
from .create_archive_response import CreateArchiveResponse, CreateArchiveResponseDict
from .create_connection_api_key_auth_request_parameters import (
    CreateConnectionApiKeyAuthRequestParameters,
    CreateConnectionApiKeyAuthRequestParametersDict,
)
from .create_connection_auth_request_parameters import (
    CreateConnectionAuthRequestParameters,
    CreateConnectionAuthRequestParametersDict,
)
from .create_connection_basic_auth_request_parameters import (
    CreateConnectionBasicAuthRequestParameters,
    CreateConnectionBasicAuthRequestParametersDict,
)
from .create_connection_o_auth_client_request_parameters import (
    CreateConnectionOAuthClientRequestParameters,
    CreateConnectionOAuthClientRequestParametersDict,
)
from .create_connection_o_auth_request_parameters import (
    CreateConnectionOAuthRequestParameters,
    CreateConnectionOAuthRequestParametersDict,
)
from .create_connection_request import CreateConnectionRequest, CreateConnectionRequestDict
from .create_connection_response import CreateConnectionResponse, CreateConnectionResponseDict
from .create_endpoint_request import CreateEndpointRequest, CreateEndpointRequestDict
from .create_endpoint_response import CreateEndpointResponse, CreateEndpointResponseDict
from .create_event_bus_request import CreateEventBusRequest, CreateEventBusRequestDict
from .create_event_bus_response import CreateEventBusResponse, CreateEventBusResponseDict
from .create_partner_event_source_request import CreatePartnerEventSourceRequest, CreatePartnerEventSourceRequestDict
from .create_partner_event_source_response import CreatePartnerEventSourceResponse, CreatePartnerEventSourceResponseDict
from .deactivate_event_source_request import DeactivateEventSourceRequest, DeactivateEventSourceRequestDict
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .deauthorize_connection_request import DeauthorizeConnectionRequest, DeauthorizeConnectionRequestDict
from .deauthorize_connection_response import DeauthorizeConnectionResponse, DeauthorizeConnectionResponseDict
from .delete_api_destination_request import DeleteApiDestinationRequest, DeleteApiDestinationRequestDict
from .delete_archive_request import DeleteArchiveRequest, DeleteArchiveRequestDict
from .delete_connection_request import DeleteConnectionRequest, DeleteConnectionRequestDict
from .delete_connection_response import DeleteConnectionResponse, DeleteConnectionResponseDict
from .delete_endpoint_request import DeleteEndpointRequest, DeleteEndpointRequestDict
from .delete_event_bus_request import DeleteEventBusRequest, DeleteEventBusRequestDict
from .delete_partner_event_source_request import DeletePartnerEventSourceRequest, DeletePartnerEventSourceRequestDict
from .delete_rule_request import DeleteRuleRequest, DeleteRuleRequestDict
from .describe_api_destination_request import DescribeApiDestinationRequest, DescribeApiDestinationRequestDict
from .describe_api_destination_response import DescribeApiDestinationResponse, DescribeApiDestinationResponseDict
from .describe_archive_request import DescribeArchiveRequest, DescribeArchiveRequestDict
from .describe_archive_response import DescribeArchiveResponse, DescribeArchiveResponseDict
from .describe_connection_connectivity_parameters import (
    DescribeConnectionConnectivityParameters,
    DescribeConnectionConnectivityParametersDict,
)
from .describe_connection_request import DescribeConnectionRequest, DescribeConnectionRequestDict
from .describe_connection_resource_parameters import (
    DescribeConnectionResourceParameters,
    DescribeConnectionResourceParametersDict,
)
from .describe_connection_response import DescribeConnectionResponse, DescribeConnectionResponseDict
from .describe_endpoint_request import DescribeEndpointRequest, DescribeEndpointRequestDict
from .describe_endpoint_response import DescribeEndpointResponse, DescribeEndpointResponseDict
from .describe_event_bus_request import DescribeEventBusRequest, DescribeEventBusRequestDict
from .describe_event_bus_response import DescribeEventBusResponse, DescribeEventBusResponseDict
from .describe_event_source_request import DescribeEventSourceRequest, DescribeEventSourceRequestDict
from .describe_event_source_response import DescribeEventSourceResponse, DescribeEventSourceResponseDict
from .describe_partner_event_source_request import (
    DescribePartnerEventSourceRequest,
    DescribePartnerEventSourceRequestDict,
)
from .describe_partner_event_source_response import (
    DescribePartnerEventSourceResponse,
    DescribePartnerEventSourceResponseDict,
)
from .describe_replay_request import DescribeReplayRequest, DescribeReplayRequestDict
from .describe_replay_response import DescribeReplayResponse, DescribeReplayResponseDict
from .describe_rule_request import DescribeRuleRequest, DescribeRuleRequestDict
from .describe_rule_response import DescribeRuleResponse, DescribeRuleResponseDict
from .disable_rule_request import DisableRuleRequest, DisableRuleRequestDict
from .ecs_parameters import EcsParameters, EcsParametersDict
from .enable_rule_request import EnableRuleRequest, EnableRuleRequestDict
from .endpoint import Endpoint, EndpointDict
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .event_bus import EventBus, EventBusDict
from .event_source import EventSource, EventSourceDict
from .failover_config import FailoverConfig, FailoverConfigDict
from .http_parameters import HttpParameters, HttpParametersDict
from .input_transformer import InputTransformer, InputTransformerDict
from .internal_exception import InternalException, InternalExceptionDict
from .internal_exception_error import InternalExceptionError, InternalExceptionErrorDict
from .invalid_event_pattern_exception import InvalidEventPatternException, InvalidEventPatternExceptionDict
from .invalid_event_pattern_exception_error import (
    InvalidEventPatternExceptionError,
    InvalidEventPatternExceptionErrorDict,
)
from .kinesis_parameters import KinesisParameters, KinesisParametersDict
from .limit_exceeded_exception import LimitExceededException, LimitExceededExceptionDict
from .limit_exceeded_exception_error import LimitExceededExceptionError, LimitExceededExceptionErrorDict
from .list_api_destinations_request import ListApiDestinationsRequest, ListApiDestinationsRequestDict
from .list_api_destinations_response import ListApiDestinationsResponse, ListApiDestinationsResponseDict
from .list_archives_request import ListArchivesRequest, ListArchivesRequestDict
from .list_archives_response import ListArchivesResponse, ListArchivesResponseDict
from .list_connections_request import ListConnectionsRequest, ListConnectionsRequestDict
from .list_connections_response import ListConnectionsResponse, ListConnectionsResponseDict
from .list_endpoints_request import ListEndpointsRequest, ListEndpointsRequestDict
from .list_endpoints_response import ListEndpointsResponse, ListEndpointsResponseDict
from .list_event_buses_request import ListEventBusesRequest, ListEventBusesRequestDict
from .list_event_buses_response import ListEventBusesResponse, ListEventBusesResponseDict
from .list_event_sources_request import ListEventSourcesRequest, ListEventSourcesRequestDict
from .list_event_sources_response import ListEventSourcesResponse, ListEventSourcesResponseDict
from .list_partner_event_source_accounts_request import (
    ListPartnerEventSourceAccountsRequest,
    ListPartnerEventSourceAccountsRequestDict,
)
from .list_partner_event_source_accounts_response import (
    ListPartnerEventSourceAccountsResponse,
    ListPartnerEventSourceAccountsResponseDict,
)
from .list_partner_event_sources_request import ListPartnerEventSourcesRequest, ListPartnerEventSourcesRequestDict
from .list_partner_event_sources_response import ListPartnerEventSourcesResponse, ListPartnerEventSourcesResponseDict
from .list_replays_request import ListReplaysRequest, ListReplaysRequestDict
from .list_replays_response import ListReplaysResponse, ListReplaysResponseDict
from .list_rule_names_by_target_request import ListRuleNamesByTargetRequest, ListRuleNamesByTargetRequestDict
from .list_rule_names_by_target_response import ListRuleNamesByTargetResponse, ListRuleNamesByTargetResponseDict
from .list_rules_request import ListRulesRequest, ListRulesRequestDict
from .list_rules_response import ListRulesResponse, ListRulesResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_targets_by_rule_request import ListTargetsByRuleRequest, ListTargetsByRuleRequestDict
from .list_targets_by_rule_response import ListTargetsByRuleResponse, ListTargetsByRuleResponseDict
from .log_config import LogConfig, LogConfigDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .operation_disabled_exception import OperationDisabledException, OperationDisabledExceptionDict
from .operation_disabled_exception_error import OperationDisabledExceptionError, OperationDisabledExceptionErrorDict
from .partner_event_source import PartnerEventSource, PartnerEventSourceDict
from .partner_event_source_account import PartnerEventSourceAccount, PartnerEventSourceAccountDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict
from .primary import Primary, PrimaryDict
from .put_events_request import PutEventsRequest, PutEventsRequestDict
from .put_events_request_entry import PutEventsRequestEntry, PutEventsRequestEntryDict
from .put_events_response import PutEventsResponse, PutEventsResponseDict
from .put_events_result_entry import PutEventsResultEntry, PutEventsResultEntryDict
from .put_partner_events_request import PutPartnerEventsRequest, PutPartnerEventsRequestDict
from .put_partner_events_request_entry import PutPartnerEventsRequestEntry, PutPartnerEventsRequestEntryDict
from .put_partner_events_response import PutPartnerEventsResponse, PutPartnerEventsResponseDict
from .put_partner_events_result_entry import PutPartnerEventsResultEntry, PutPartnerEventsResultEntryDict
from .put_permission_request import PutPermissionRequest, PutPermissionRequestDict
from .put_rule_request import PutRuleRequest, PutRuleRequestDict
from .put_rule_response import PutRuleResponse, PutRuleResponseDict
from .put_targets_request import PutTargetsRequest, PutTargetsRequestDict
from .put_targets_response import PutTargetsResponse, PutTargetsResponseDict
from .put_targets_result_entry import PutTargetsResultEntry, PutTargetsResultEntryDict
from .redshift_data_parameters import RedshiftDataParameters, RedshiftDataParametersDict
from .remove_permission_request import RemovePermissionRequest, RemovePermissionRequestDict
from .remove_targets_request import RemoveTargetsRequest, RemoveTargetsRequestDict
from .remove_targets_response import RemoveTargetsResponse, RemoveTargetsResponseDict
from .remove_targets_result_entry import RemoveTargetsResultEntry, RemoveTargetsResultEntryDict
from .replay import Replay, ReplayDict
from .replay_destination import ReplayDestination, ReplayDestinationDict
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .resource_already_exists_exception import ResourceAlreadyExistsException, ResourceAlreadyExistsExceptionDict
from .resource_already_exists_exception_error import (
    ResourceAlreadyExistsExceptionError,
    ResourceAlreadyExistsExceptionErrorDict,
)
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .retry_policy import RetryPolicy, RetryPolicyDict
from .routing_config import RoutingConfig, RoutingConfigDict
from .rule import Rule, RuleDict
from .run_command_parameters import RunCommandParameters, RunCommandParametersDict
from .run_command_target import RunCommandTarget, RunCommandTargetDict
from .sage_maker_pipeline_parameter import SageMakerPipelineParameter, SageMakerPipelineParameterDict
from .sage_maker_pipeline_parameters import SageMakerPipelineParameters, SageMakerPipelineParametersDict
from .secondary import Secondary, SecondaryDict
from .sqs_parameters import SqsParameters, SqsParametersDict
from .start_replay_request import StartReplayRequest, StartReplayRequestDict
from .start_replay_response import StartReplayResponse, StartReplayResponseDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .target import Target, TargetDict
from .test_event_pattern_request import TestEventPatternRequest, TestEventPatternRequestDict
from .test_event_pattern_response import TestEventPatternResponse, TestEventPatternResponseDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_api_destination_request import UpdateApiDestinationRequest, UpdateApiDestinationRequestDict
from .update_api_destination_response import UpdateApiDestinationResponse, UpdateApiDestinationResponseDict
from .update_archive_request import UpdateArchiveRequest, UpdateArchiveRequestDict
from .update_archive_response import UpdateArchiveResponse, UpdateArchiveResponseDict
from .update_connection_api_key_auth_request_parameters import (
    UpdateConnectionApiKeyAuthRequestParameters,
    UpdateConnectionApiKeyAuthRequestParametersDict,
)
from .update_connection_auth_request_parameters import (
    UpdateConnectionAuthRequestParameters,
    UpdateConnectionAuthRequestParametersDict,
)
from .update_connection_basic_auth_request_parameters import (
    UpdateConnectionBasicAuthRequestParameters,
    UpdateConnectionBasicAuthRequestParametersDict,
)
from .update_connection_o_auth_client_request_parameters import (
    UpdateConnectionOAuthClientRequestParameters,
    UpdateConnectionOAuthClientRequestParametersDict,
)
from .update_connection_o_auth_request_parameters import (
    UpdateConnectionOAuthRequestParameters,
    UpdateConnectionOAuthRequestParametersDict,
)
from .update_connection_request import UpdateConnectionRequest, UpdateConnectionRequestDict
from .update_connection_response import UpdateConnectionResponse, UpdateConnectionResponseDict
from .update_endpoint_request import UpdateEndpointRequest, UpdateEndpointRequestDict
from .update_endpoint_response import UpdateEndpointResponse, UpdateEndpointResponseDict
from .update_event_bus_request import UpdateEventBusRequest, UpdateEventBusRequestDict
from .update_event_bus_response import UpdateEventBusResponse, UpdateEventBusResponseDict

__all__ = [
    "enums",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "ActivateEventSourceRequest",
    "ActivateEventSourceRequestDict",
    "ApiDestination",
    "ApiDestinationDict",
    "AppSyncParameters",
    "AppSyncParametersDict",
    "Archive",
    "ArchiveDict",
    "AwsVpcConfiguration",
    "AwsVpcConfigurationDict",
    "BatchArrayProperties",
    "BatchArrayPropertiesDict",
    "BatchParameters",
    "BatchParametersDict",
    "BatchRetryStrategy",
    "BatchRetryStrategyDict",
    "CancelReplayRequest",
    "CancelReplayRequestDict",
    "CancelReplayResponse",
    "CancelReplayResponseDict",
    "CapacityProviderStrategyItem",
    "CapacityProviderStrategyItemDict",
    "ConcurrentModificationException",
    "ConcurrentModificationExceptionDict",
    "ConcurrentModificationExceptionError",
    "ConcurrentModificationExceptionErrorDict",
    "Condition",
    "ConditionDict",
    "Connection",
    "ConnectionApiKeyAuthResponseParameters",
    "ConnectionApiKeyAuthResponseParametersDict",
    "ConnectionAuthResponseParameters",
    "ConnectionAuthResponseParametersDict",
    "ConnectionBasicAuthResponseParameters",
    "ConnectionBasicAuthResponseParametersDict",
    "ConnectionBodyParameter",
    "ConnectionBodyParameterDict",
    "ConnectionDict",
    "ConnectionHeaderParameter",
    "ConnectionHeaderParameterDict",
    "ConnectionHttpParameters",
    "ConnectionHttpParametersDict",
    "ConnectionOAuthClientResponseParameters",
    "ConnectionOAuthClientResponseParametersDict",
    "ConnectionOAuthResponseParameters",
    "ConnectionOAuthResponseParametersDict",
    "ConnectionQueryStringParameter",
    "ConnectionQueryStringParameterDict",
    "ConnectivityResourceConfigurationArn",
    "ConnectivityResourceConfigurationArnDict",
    "ConnectivityResourceParameters",
    "ConnectivityResourceParametersDict",
    "CreateApiDestinationRequest",
    "CreateApiDestinationRequestDict",
    "CreateApiDestinationResponse",
    "CreateApiDestinationResponseDict",
    "CreateArchiveRequest",
    "CreateArchiveRequestDict",
    "CreateArchiveResponse",
    "CreateArchiveResponseDict",
    "CreateConnectionApiKeyAuthRequestParameters",
    "CreateConnectionApiKeyAuthRequestParametersDict",
    "CreateConnectionAuthRequestParameters",
    "CreateConnectionAuthRequestParametersDict",
    "CreateConnectionBasicAuthRequestParameters",
    "CreateConnectionBasicAuthRequestParametersDict",
    "CreateConnectionOAuthClientRequestParameters",
    "CreateConnectionOAuthClientRequestParametersDict",
    "CreateConnectionOAuthRequestParameters",
    "CreateConnectionOAuthRequestParametersDict",
    "CreateConnectionRequest",
    "CreateConnectionRequestDict",
    "CreateConnectionResponse",
    "CreateConnectionResponseDict",
    "CreateEndpointRequest",
    "CreateEndpointRequestDict",
    "CreateEndpointResponse",
    "CreateEndpointResponseDict",
    "CreateEventBusRequest",
    "CreateEventBusRequestDict",
    "CreateEventBusResponse",
    "CreateEventBusResponseDict",
    "CreatePartnerEventSourceRequest",
    "CreatePartnerEventSourceRequestDict",
    "CreatePartnerEventSourceResponse",
    "CreatePartnerEventSourceResponseDict",
    "DeactivateEventSourceRequest",
    "DeactivateEventSourceRequestDict",
    "DeadLetterConfig",
    "DeadLetterConfigDict",
    "DeauthorizeConnectionRequest",
    "DeauthorizeConnectionRequestDict",
    "DeauthorizeConnectionResponse",
    "DeauthorizeConnectionResponseDict",
    "DeleteApiDestinationRequest",
    "DeleteApiDestinationRequestDict",
    "DeleteArchiveRequest",
    "DeleteArchiveRequestDict",
    "DeleteConnectionRequest",
    "DeleteConnectionRequestDict",
    "DeleteConnectionResponse",
    "DeleteConnectionResponseDict",
    "DeleteEndpointRequest",
    "DeleteEndpointRequestDict",
    "DeleteEventBusRequest",
    "DeleteEventBusRequestDict",
    "DeletePartnerEventSourceRequest",
    "DeletePartnerEventSourceRequestDict",
    "DeleteRuleRequest",
    "DeleteRuleRequestDict",
    "DescribeApiDestinationRequest",
    "DescribeApiDestinationRequestDict",
    "DescribeApiDestinationResponse",
    "DescribeApiDestinationResponseDict",
    "DescribeArchiveRequest",
    "DescribeArchiveRequestDict",
    "DescribeArchiveResponse",
    "DescribeArchiveResponseDict",
    "DescribeConnectionConnectivityParameters",
    "DescribeConnectionConnectivityParametersDict",
    "DescribeConnectionRequest",
    "DescribeConnectionRequestDict",
    "DescribeConnectionResourceParameters",
    "DescribeConnectionResourceParametersDict",
    "DescribeConnectionResponse",
    "DescribeConnectionResponseDict",
    "DescribeEndpointRequest",
    "DescribeEndpointRequestDict",
    "DescribeEndpointResponse",
    "DescribeEndpointResponseDict",
    "DescribeEventBusRequest",
    "DescribeEventBusRequestDict",
    "DescribeEventBusResponse",
    "DescribeEventBusResponseDict",
    "DescribeEventSourceRequest",
    "DescribeEventSourceRequestDict",
    "DescribeEventSourceResponse",
    "DescribeEventSourceResponseDict",
    "DescribePartnerEventSourceRequest",
    "DescribePartnerEventSourceRequestDict",
    "DescribePartnerEventSourceResponse",
    "DescribePartnerEventSourceResponseDict",
    "DescribeReplayRequest",
    "DescribeReplayRequestDict",
    "DescribeReplayResponse",
    "DescribeReplayResponseDict",
    "DescribeRuleRequest",
    "DescribeRuleRequestDict",
    "DescribeRuleResponse",
    "DescribeRuleResponseDict",
    "DisableRuleRequest",
    "DisableRuleRequestDict",
    "EcsParameters",
    "EcsParametersDict",
    "EnableRuleRequest",
    "EnableRuleRequestDict",
    "Endpoint",
    "EndpointDict",
    "EndpointEventBus",
    "EndpointEventBusDict",
    "EventBus",
    "EventBusDict",
    "EventSource",
    "EventSourceDict",
    "FailoverConfig",
    "FailoverConfigDict",
    "HttpParameters",
    "HttpParametersDict",
    "InputTransformer",
    "InputTransformerDict",
    "InternalException",
    "InternalExceptionDict",
    "InternalExceptionError",
    "InternalExceptionErrorDict",
    "InvalidEventPatternException",
    "InvalidEventPatternExceptionDict",
    "InvalidEventPatternExceptionError",
    "InvalidEventPatternExceptionErrorDict",
    "KinesisParameters",
    "KinesisParametersDict",
    "LimitExceededException",
    "LimitExceededExceptionDict",
    "LimitExceededExceptionError",
    "LimitExceededExceptionErrorDict",
    "ListApiDestinationsRequest",
    "ListApiDestinationsRequestDict",
    "ListApiDestinationsResponse",
    "ListApiDestinationsResponseDict",
    "ListArchivesRequest",
    "ListArchivesRequestDict",
    "ListArchivesResponse",
    "ListArchivesResponseDict",
    "ListConnectionsRequest",
    "ListConnectionsRequestDict",
    "ListConnectionsResponse",
    "ListConnectionsResponseDict",
    "ListEndpointsRequest",
    "ListEndpointsRequestDict",
    "ListEndpointsResponse",
    "ListEndpointsResponseDict",
    "ListEventBusesRequest",
    "ListEventBusesRequestDict",
    "ListEventBusesResponse",
    "ListEventBusesResponseDict",
    "ListEventSourcesRequest",
    "ListEventSourcesRequestDict",
    "ListEventSourcesResponse",
    "ListEventSourcesResponseDict",
    "ListPartnerEventSourceAccountsRequest",
    "ListPartnerEventSourceAccountsRequestDict",
    "ListPartnerEventSourceAccountsResponse",
    "ListPartnerEventSourceAccountsResponseDict",
    "ListPartnerEventSourcesRequest",
    "ListPartnerEventSourcesRequestDict",
    "ListPartnerEventSourcesResponse",
    "ListPartnerEventSourcesResponseDict",
    "ListReplaysRequest",
    "ListReplaysRequestDict",
    "ListReplaysResponse",
    "ListReplaysResponseDict",
    "ListRuleNamesByTargetRequest",
    "ListRuleNamesByTargetRequestDict",
    "ListRuleNamesByTargetResponse",
    "ListRuleNamesByTargetResponseDict",
    "ListRulesRequest",
    "ListRulesRequestDict",
    "ListRulesResponse",
    "ListRulesResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListTargetsByRuleRequest",
    "ListTargetsByRuleRequestDict",
    "ListTargetsByRuleResponse",
    "ListTargetsByRuleResponseDict",
    "LogConfig",
    "LogConfigDict",
    "NetworkConfiguration",
    "NetworkConfigurationDict",
    "OperationDisabledException",
    "OperationDisabledExceptionDict",
    "OperationDisabledExceptionError",
    "OperationDisabledExceptionErrorDict",
    "PartnerEventSource",
    "PartnerEventSourceAccount",
    "PartnerEventSourceAccountDict",
    "PartnerEventSourceDict",
    "PlacementConstraint",
    "PlacementConstraintDict",
    "PlacementStrategy",
    "PlacementStrategyDict",
    "Primary",
    "PrimaryDict",
    "PutEventsRequest",
    "PutEventsRequestDict",
    "PutEventsRequestEntry",
    "PutEventsRequestEntryDict",
    "PutEventsResponse",
    "PutEventsResponseDict",
    "PutEventsResultEntry",
    "PutEventsResultEntryDict",
    "PutPartnerEventsRequest",
    "PutPartnerEventsRequestDict",
    "PutPartnerEventsRequestEntry",
    "PutPartnerEventsRequestEntryDict",
    "PutPartnerEventsResponse",
    "PutPartnerEventsResponseDict",
    "PutPartnerEventsResultEntry",
    "PutPartnerEventsResultEntryDict",
    "PutPermissionRequest",
    "PutPermissionRequestDict",
    "PutRuleRequest",
    "PutRuleRequestDict",
    "PutRuleResponse",
    "PutRuleResponseDict",
    "PutTargetsRequest",
    "PutTargetsRequestDict",
    "PutTargetsResponse",
    "PutTargetsResponseDict",
    "PutTargetsResultEntry",
    "PutTargetsResultEntryDict",
    "RedshiftDataParameters",
    "RedshiftDataParametersDict",
    "RemovePermissionRequest",
    "RemovePermissionRequestDict",
    "RemoveTargetsRequest",
    "RemoveTargetsRequestDict",
    "RemoveTargetsResponse",
    "RemoveTargetsResponseDict",
    "RemoveTargetsResultEntry",
    "RemoveTargetsResultEntryDict",
    "Replay",
    "ReplayDestination",
    "ReplayDestinationDict",
    "ReplayDict",
    "ReplicationConfig",
    "ReplicationConfigDict",
    "ResourceAlreadyExistsException",
    "ResourceAlreadyExistsExceptionDict",
    "ResourceAlreadyExistsExceptionError",
    "ResourceAlreadyExistsExceptionErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "RetryPolicy",
    "RetryPolicyDict",
    "RoutingConfig",
    "RoutingConfigDict",
    "Rule",
    "RuleDict",
    "RunCommandParameters",
    "RunCommandParametersDict",
    "RunCommandTarget",
    "RunCommandTargetDict",
    "SageMakerPipelineParameter",
    "SageMakerPipelineParameterDict",
    "SageMakerPipelineParameters",
    "SageMakerPipelineParametersDict",
    "Secondary",
    "SecondaryDict",
    "SqsParameters",
    "SqsParametersDict",
    "StartReplayRequest",
    "StartReplayRequestDict",
    "StartReplayResponse",
    "StartReplayResponseDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "Target",
    "TargetDict",
    "TestEventPatternRequest",
    "TestEventPatternRequestDict",
    "TestEventPatternResponse",
    "TestEventPatternResponseDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateApiDestinationRequest",
    "UpdateApiDestinationRequestDict",
    "UpdateApiDestinationResponse",
    "UpdateApiDestinationResponseDict",
    "UpdateArchiveRequest",
    "UpdateArchiveRequestDict",
    "UpdateArchiveResponse",
    "UpdateArchiveResponseDict",
    "UpdateConnectionApiKeyAuthRequestParameters",
    "UpdateConnectionApiKeyAuthRequestParametersDict",
    "UpdateConnectionAuthRequestParameters",
    "UpdateConnectionAuthRequestParametersDict",
    "UpdateConnectionBasicAuthRequestParameters",
    "UpdateConnectionBasicAuthRequestParametersDict",
    "UpdateConnectionOAuthClientRequestParameters",
    "UpdateConnectionOAuthClientRequestParametersDict",
    "UpdateConnectionOAuthRequestParameters",
    "UpdateConnectionOAuthRequestParametersDict",
    "UpdateConnectionRequest",
    "UpdateConnectionRequestDict",
    "UpdateConnectionResponse",
    "UpdateConnectionResponseDict",
    "UpdateEndpointRequest",
    "UpdateEndpointRequestDict",
    "UpdateEndpointResponse",
    "UpdateEndpointResponseDict",
    "UpdateEventBusRequest",
    "UpdateEventBusRequestDict",
    "UpdateEventBusResponse",
    "UpdateEventBusResponseDict",
]
