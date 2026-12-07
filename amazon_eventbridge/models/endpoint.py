from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_event_bus import EndpointEventBus, EndpointEventBusDict
from .enums.state_endpoint import StateEndpointOrStr
from .replication_config import ReplicationConfig, ReplicationConfigDict
from .routing_config import RoutingConfig, RoutingConfigDict


class Endpoint(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the endpoint."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the endpoint."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the endpoint."""

    routing_config: Optional[RoutingConfig] = Field(default=UNSET, alias="RoutingConfig")
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")
    event_buses: Optional[list[EndpointEventBus]] = Field(default=UNSET, alias="EventBuses")
    """The event buses being used by the endpoint."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role used by event replication for the endpoint."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The URL subdomain of the endpoint. For example, if the URL for Endpoint is
    https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is abcde.veo."""

    endpoint_url: Optional[str] = Field(default=UNSET, alias="EndpointUrl")
    """The URL of the endpoint."""

    state: Optional[StateEndpointOrStr] = Field(default=UNSET, alias="State")
    """The current state of the endpoint."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason the endpoint is in its current state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the endpoint was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last time the endpoint was modified."""


class EndpointDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    arn: NotRequired[str]
    routing_config: NotRequired[RoutingConfigDict]
    replication_config: NotRequired[ReplicationConfigDict]
    event_buses: NotRequired[list[EndpointEventBusDict]]
    role_arn: NotRequired[str]
    endpoint_id: NotRequired[str]
    endpoint_url: NotRequired[str]
    state: NotRequired[StateEndpointOrStr]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
