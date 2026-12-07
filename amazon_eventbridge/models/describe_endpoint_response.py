from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .enums.state_describe_endpoint_response import StateDescribeEndpointResponseOrStr
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .routing_config import RoutingConfig, RoutingConfigDict


class DescribeEndpointResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the endpoint you asked for information about."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the endpoint you asked for information about."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the endpoint you asked for information about."""

    routing_config: Optional[RoutingConfig] = Field(default=UNSET, alias="RoutingConfig")
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")
    event_buses: Optional[list[EndpointEventBus]] = Field(default=UNSET, alias="EventBuses")
    """The event buses being used by the endpoint you asked for information about."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role used by the endpoint you asked for information about."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The ID of the endpoint you asked for information about."""

    endpoint_url: Optional[str] = Field(default=UNSET, alias="EndpointUrl")
    """The URL of the endpoint you asked for information about."""

    state: Optional[StateDescribeEndpointResponseOrStr] = Field(default=UNSET, alias="State")
    """The current state of the endpoint you asked for information about."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason the endpoint you asked for information about is in its current state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the endpoint you asked for information about was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time the endpoint you asked for information about was modified."""


class DescribeEndpointResponseDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    arn: NotRequired[str]
    routing_config: NotRequired[RoutingConfigDict]
    replication_config: NotRequired[ReplicationConfigDict]
    event_buses: NotRequired[list[EndpointEventBusDict]]
    role_arn: NotRequired[str]
    endpoint_id: NotRequired[str]
    endpoint_url: NotRequired[str]
    state: NotRequired[StateDescribeEndpointResponseOrStr]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
