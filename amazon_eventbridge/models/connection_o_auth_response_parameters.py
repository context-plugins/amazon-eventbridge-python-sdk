from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .connection_o_auth_client_response_parameters import (
    ConnectionOAuthClientResponseParameters,
    ConnectionOAuthClientResponseParametersDict,
)
from .enums.http_method_amazon_event_bridge_connection_api import HttpMethodAmazonEventBridgeConnectionApiOrStr


class ConnectionOAuthResponseParameters(SdkBaseModel):
    client_parameters: Optional[ConnectionOAuthClientResponseParameters] = Field(
        default=UNSET, alias="ClientParameters"
    )
    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="AuthorizationEndpoint")
    """The URL to the HTTP endpoint that authorized the request."""

    http_method: Optional[HttpMethodAmazonEventBridgeConnectionApiOrStr] = Field(default=UNSET, alias="HttpMethod")
    """The method used to connect to the HTTP endpoint."""

    o_auth_http_parameters: Optional[ConnectionHttpParameters] = Field(default=UNSET, alias="OAuthHttpParameters")


class ConnectionOAuthResponseParametersDict(TypedDict):
    client_parameters: NotRequired[ConnectionOAuthClientResponseParametersDict]
    authorization_endpoint: NotRequired[str]
    http_method: NotRequired[HttpMethodAmazonEventBridgeConnectionApiOrStr]
    o_auth_http_parameters: NotRequired[ConnectionHttpParametersDict]
