from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .routing_config import RoutingConfig, RoutingConfigDict


class CreateEndpointRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the global endpoint. For example, "Name":"us-east-2-custom_bus_A-endpoint"."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the global endpoint."""

    routing_config: RoutingConfig = Field(alias="RoutingConfig")
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")
    event_buses: list[EndpointEventBus] = Field(alias="EventBuses")
    """Define the event buses used. The names of the event buses must be identical in each Region."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role used for replication."""


class CreateEndpointRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_config: RoutingConfigDict
    replication_config: NotRequired[ReplicationConfigDict]
    event_buses: list[EndpointEventBusDict]
    role_arn: NotRequired[str]
