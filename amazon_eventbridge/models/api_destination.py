from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.api_destination_state import ApiDestinationStateOrStr
from .enums.http_method_model import HttpMethodModelOrStr


class ApiDestination(SdkBaseModel):
    api_destination_arn: Optional[str] = Field(default=UNSET, alias="ApiDestinationArn")
    """The ARN of the API destination."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the API destination."""

    api_destination_state: Optional[ApiDestinationStateOrStr] = Field(default=UNSET, alias="ApiDestinationState")
    """The state of the API destination."""

    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection specified for the API destination."""

    invocation_endpoint: Optional[str] = Field(default=UNSET, alias="InvocationEndpoint")
    """The URL to the endpoint for the API destination."""

    http_method: Optional[HttpMethodModelOrStr] = Field(default=UNSET, alias="HttpMethod")
    """The method to use to connect to the HTTP endpoint."""

    invocation_rate_limit_per_second: Optional[int] = Field(default=UNSET, alias="InvocationRateLimitPerSecond")
    """The maximum number of invocations per second to send to the HTTP endpoint."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the API destination was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the API destination was last modified."""


class ApiDestinationDict(TypedDict):
    api_destination_arn: NotRequired[str]
    name: NotRequired[str]
    api_destination_state: NotRequired[ApiDestinationStateOrStr]
    connection_arn: NotRequired[str]
    invocation_endpoint: NotRequired[str]
    http_method: NotRequired[HttpMethodModelOrStr]
    invocation_rate_limit_per_second: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
