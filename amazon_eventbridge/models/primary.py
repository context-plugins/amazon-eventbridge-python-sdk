from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Primary(SdkBaseModel):
    health_check: str = Field(alias="HealthCheck")
    """The ARN of the health check used by the endpoint to determine whether failover is triggered."""


class PrimaryDict(TypedDict):
    health_check: str
