from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectivityResourceConfigurationArn(SdkBaseModel):
    resource_configuration_arn: str = Field(alias="ResourceConfigurationArn")
    """The Amazon Resource Name (ARN) of the Amazon VPC Lattice resource configuration for the resource endpoint."""


class ConnectivityResourceConfigurationArnDict(TypedDict):
    resource_configuration_arn: str
