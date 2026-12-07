from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .enums.state_create_endpoint_response import StateCreateEndpointResponseOrStr
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .routing_config import RoutingConfig, RoutingConfigDict


class CreateEndpointResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the endpoint that was created by this request."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the endpoint that was created by this request."""

    routing_config: Optional[RoutingConfig] = Field(default=UNSET, alias="RoutingConfig")
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")
    event_buses: Optional[list[EndpointEventBus]] = Field(default=UNSET, alias="EventBuses")
    """The event buses used by this request."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role used by event replication for this request."""

    state: Optional[StateCreateEndpointResponseOrStr] = Field(default=UNSET, alias="State")
    """The state of the endpoint that was created by this request."""


class CreateEndpointResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    routing_config: NotRequired[RoutingConfigDict]
    replication_config: NotRequired[ReplicationConfigDict]
    event_buses: NotRequired[list[EndpointEventBusDict]]
    role_arn: NotRequired[str]
    state: NotRequired[StateCreateEndpointResponseOrStr]
