from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_api_key_auth_response_parameters import (
    ConnectionApiKeyAuthResponseParameters,
    ConnectionApiKeyAuthResponseParametersDict,
)
from .connection_basic_auth_response_parameters import (
    ConnectionBasicAuthResponseParameters,
    ConnectionBasicAuthResponseParametersDict,
)
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .connection_o_auth_response_parameters import (
    ConnectionOAuthResponseParameters,
    ConnectionOAuthResponseParametersDict,
)
from .describe_connection_connectivity_parameters import (
    DescribeConnectionConnectivityParameters,
    DescribeConnectionConnectivityParametersDict,
)


class ConnectionAuthResponseParameters(SdkBaseModel):
    basic_auth_parameters: Optional[ConnectionBasicAuthResponseParameters] = Field(
        default=UNSET, alias="BasicAuthParameters"
    )
    o_auth_parameters: Optional[ConnectionOAuthResponseParameters] = Field(default=UNSET, alias="OAuthParameters")
    api_key_auth_parameters: Optional[ConnectionApiKeyAuthResponseParameters] = Field(
        default=UNSET, alias="ApiKeyAuthParameters"
    )
    invocation_http_parameters: Optional[ConnectionHttpParameters] = Field(
        default=UNSET, alias="InvocationHttpParameters"
    )
    connectivity_parameters: Optional[DescribeConnectionConnectivityParameters] = Field(
        default=UNSET, alias="ConnectivityParameters"
    )


class ConnectionAuthResponseParametersDict(TypedDict):
    basic_auth_parameters: NotRequired[ConnectionBasicAuthResponseParametersDict]
    o_auth_parameters: NotRequired[ConnectionOAuthResponseParametersDict]
    api_key_auth_parameters: NotRequired[ConnectionApiKeyAuthResponseParametersDict]
    invocation_http_parameters: NotRequired[ConnectionHttpParametersDict]
    connectivity_parameters: NotRequired[DescribeConnectionConnectivityParametersDict]
