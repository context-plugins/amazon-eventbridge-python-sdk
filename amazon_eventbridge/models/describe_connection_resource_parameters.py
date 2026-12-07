from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeConnectionResourceParameters(SdkBaseModel):
    resource_configuration_arn: str = Field(alias="ResourceConfigurationArn")
    """The Amazon Resource Name (ARN) of the resource configuration for the private API."""

    resource_association_arn: str = Field(alias="ResourceAssociationArn")
    """For connections to private APIs, the Amazon Resource Name (ARN) of the resource association EventBridge created
    between the connection and the private API's resource configuration. For more information, see Managing service
    network resource associations for connections in the Amazon EventBridge User Guide ."""


class DescribeConnectionResourceParametersDict(TypedDict):
    resource_configuration_arn: str
    resource_association_arn: str
