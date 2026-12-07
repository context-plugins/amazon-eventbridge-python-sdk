from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connectivity_resource_configuration_arn import (
    ConnectivityResourceConfigurationArn,
    ConnectivityResourceConfigurationArnDict,
)


class ConnectivityResourceParameters(SdkBaseModel):
    resource_parameters: ConnectivityResourceConfigurationArn = Field(alias="ResourceParameters")


class ConnectivityResourceParametersDict(TypedDict):
    resource_parameters: ConnectivityResourceConfigurationArnDict
