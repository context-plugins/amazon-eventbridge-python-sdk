from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .connectivity_resource_parameters import ConnectivityResourceParameters, ConnectivityResourceParametersDict
from .create_connection_api_key_auth_request_parameters import (
    CreateConnectionApiKeyAuthRequestParameters,
    CreateConnectionApiKeyAuthRequestParametersDict,
)
from .create_connection_basic_auth_request_parameters import (
    CreateConnectionBasicAuthRequestParameters,
    CreateConnectionBasicAuthRequestParametersDict,
)
from .create_connection_o_auth_request_parameters import (
    CreateConnectionOAuthRequestParameters,
    CreateConnectionOAuthRequestParametersDict,
)


class CreateConnectionAuthRequestParameters(SdkBaseModel):
    basic_auth_parameters: Optional[CreateConnectionBasicAuthRequestParameters] = Field(
        default=UNSET, alias="BasicAuthParameters"
    )
    o_auth_parameters: Optional[CreateConnectionOAuthRequestParameters] = Field(default=UNSET, alias="OAuthParameters")
    api_key_auth_parameters: Optional[CreateConnectionApiKeyAuthRequestParameters] = Field(
        default=UNSET, alias="ApiKeyAuthParameters"
    )
    invocation_http_parameters: Optional[ConnectionHttpParameters] = Field(
        default=UNSET, alias="InvocationHttpParameters"
    )
    connectivity_parameters: Optional[ConnectivityResourceParameters] = Field(
        default=UNSET, alias="ConnectivityParameters"
    )


class CreateConnectionAuthRequestParametersDict(TypedDict):
    basic_auth_parameters: NotRequired[CreateConnectionBasicAuthRequestParametersDict]
    o_auth_parameters: NotRequired[CreateConnectionOAuthRequestParametersDict]
    api_key_auth_parameters: NotRequired[CreateConnectionApiKeyAuthRequestParametersDict]
    invocation_http_parameters: NotRequired[ConnectionHttpParametersDict]
    connectivity_parameters: NotRequired[ConnectivityResourceParametersDict]
