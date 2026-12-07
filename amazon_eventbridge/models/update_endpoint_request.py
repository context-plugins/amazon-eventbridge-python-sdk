from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .routing_config import RoutingConfig, RoutingConfigDict


class UpdateEndpointRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the endpoint you want to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the endpoint."""

    routing_config: Optional[RoutingConfig] = Field(default=UNSET, alias="RoutingConfig")
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")
    event_buses: Optional[list[EndpointEventBus]] = Field(default=UNSET, alias="EventBuses")
    """Define event buses used for replication."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role used by event replication for this request."""


class UpdateEndpointRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_config: NotRequired[RoutingConfigDict]
    replication_config: NotRequired[ReplicationConfigDict]
    event_buses: NotRequired[list[EndpointEventBusDict]]
    role_arn: NotRequired[str]
