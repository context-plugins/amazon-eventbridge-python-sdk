from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EndpointEventBus(SdkBaseModel):
    event_bus_arn: str = Field(alias="EventBusArn")
    """The ARN of the event bus the endpoint is associated with."""


class EndpointEventBusDict(TypedDict):
    event_bus_arn: str
