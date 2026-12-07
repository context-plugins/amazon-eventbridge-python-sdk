from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_method_create_api_destination_request import HttpMethodCreateApiDestinationRequestOrStr


class CreateApiDestinationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the API destination to create."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the API destination to create."""

    connection_arn: str = Field(alias="ConnectionArn")
    """The ARN of the connection to use for the API destination. The destination endpoint must support the authorization
    type specified for the connection."""

    invocation_endpoint: str = Field(alias="InvocationEndpoint")
    """The URL to the HTTP invocation endpoint for the API destination."""

    http_method: HttpMethodCreateApiDestinationRequestOrStr = Field(alias="HttpMethod")
    """The method to use for the request to the HTTP invocation endpoint."""

    invocation_rate_limit_per_second: Optional[int] = Field(default=UNSET, alias="InvocationRateLimitPerSecond")
    """The maximum number of requests per second to send to the HTTP invocation endpoint."""


class CreateApiDestinationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    connection_arn: str
    invocation_endpoint: str
    http_method: HttpMethodCreateApiDestinationRequestOrStr
    invocation_rate_limit_per_second: NotRequired[int]
