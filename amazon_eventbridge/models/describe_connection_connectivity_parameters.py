from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .describe_connection_resource_parameters import (
    DescribeConnectionResourceParameters,
    DescribeConnectionResourceParametersDict,
)


class DescribeConnectionConnectivityParameters(SdkBaseModel):
    resource_parameters: DescribeConnectionResourceParameters = Field(alias="ResourceParameters")


class DescribeConnectionConnectivityParametersDict(TypedDict):
    resource_parameters: DescribeConnectionResourceParametersDict
