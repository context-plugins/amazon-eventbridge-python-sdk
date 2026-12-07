from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failover_config import FailoverConfig, FailoverConfigDict


class RoutingConfig(SdkBaseModel):
    failover_config: FailoverConfig = Field(alias="FailoverConfig")


class RoutingConfigDict(TypedDict):
    failover_config: FailoverConfigDict
