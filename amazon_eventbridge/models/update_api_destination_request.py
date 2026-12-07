from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_method_update_api_destination_request import HttpMethodUpdateApiDestinationRequestOrStr


class UpdateApiDestinationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the API destination to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The name of the API destination to update."""

    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection to use for the API destination."""

    invocation_endpoint: Optional[str] = Field(default=UNSET, alias="InvocationEndpoint")
    """The URL to the endpoint to use for the API destination."""

    http_method: Optional[HttpMethodUpdateApiDestinationRequestOrStr] = Field(default=UNSET, alias="HttpMethod")
    """The method to use for the API destination."""

    invocation_rate_limit_per_second: Optional[int] = Field(default=UNSET, alias="InvocationRateLimitPerSecond")
    """The maximum number of invocations per second to send to the API destination."""


class UpdateApiDestinationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    connection_arn: NotRequired[str]
    invocation_endpoint: NotRequired[str]
    http_method: NotRequired[HttpMethodUpdateApiDestinationRequestOrStr]
    invocation_rate_limit_per_second: NotRequired[int]
