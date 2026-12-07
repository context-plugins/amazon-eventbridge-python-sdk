from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.api_destination_state_describe_api_destination_response import (
    ApiDestinationStateDescribeApiDestinationResponseOrStr,
)
from .enums.http_method_model import HttpMethodModelOrStr


class DescribeApiDestinationResponse(SdkBaseModel):
    api_destination_arn: Optional[str] = Field(default=UNSET, alias="ApiDestinationArn")
    """The ARN of the API destination retrieved."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the API destination retrieved."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the API destination retrieved."""

    api_destination_state: Optional[ApiDestinationStateDescribeApiDestinationResponseOrStr] = Field(
        default=UNSET, alias="ApiDestinationState"
    )
    """The state of the API destination retrieved."""

    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection specified for the API destination retrieved."""

    invocation_endpoint: Optional[str] = Field(default=UNSET, alias="InvocationEndpoint")
    """The URL to use to connect to the HTTP endpoint."""

    http_method: Optional[HttpMethodModelOrStr] = Field(default=UNSET, alias="HttpMethod")
    """The method to use to connect to the HTTP endpoint."""

    invocation_rate_limit_per_second: Optional[int] = Field(default=UNSET, alias="InvocationRateLimitPerSecond")
    """The maximum number of invocations per second to specified for the API destination. Note that if you set the
    invocation rate maximum to a value lower the rate necessary to send all events received on to the destination HTTP
    endpoint, some events may not be delivered within the 24-hour retry window. If you plan to set the rate lower than
    the rate necessary to deliver all events, consider using a dead-letter queue to catch events that are not delivered
    within 24 hours."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the API destination was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the API destination was last modified."""


class DescribeApiDestinationResponseDict(TypedDict):
    api_destination_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    api_destination_state: NotRequired[ApiDestinationStateDescribeApiDestinationResponseOrStr]
    connection_arn: NotRequired[str]
    invocation_endpoint: NotRequired[str]
    http_method: NotRequired[HttpMethodModelOrStr]
    invocation_rate_limit_per_second: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
