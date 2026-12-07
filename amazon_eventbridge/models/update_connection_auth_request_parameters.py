from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .connectivity_resource_parameters import ConnectivityResourceParameters, ConnectivityResourceParametersDict
from .update_connection_api_key_auth_request_parameters import (
    UpdateConnectionApiKeyAuthRequestParameters,
    UpdateConnectionApiKeyAuthRequestParametersDict,
)
from .update_connection_basic_auth_request_parameters import (
    UpdateConnectionBasicAuthRequestParameters,
    UpdateConnectionBasicAuthRequestParametersDict,
)
from .update_connection_o_auth_request_parameters import (
    UpdateConnectionOAuthRequestParameters,
    UpdateConnectionOAuthRequestParametersDict,
)


class UpdateConnectionAuthRequestParameters(SdkBaseModel):
    basic_auth_parameters: Optional[UpdateConnectionBasicAuthRequestParameters] = Field(
        default=UNSET, alias="BasicAuthParameters"
    )
    o_auth_parameters: Optional[UpdateConnectionOAuthRequestParameters] = Field(default=UNSET, alias="OAuthParameters")
    api_key_auth_parameters: Optional[UpdateConnectionApiKeyAuthRequestParameters] = Field(
        default=UNSET, alias="ApiKeyAuthParameters"
    )
    invocation_http_parameters: Optional[ConnectionHttpParameters] = Field(
        default=UNSET, alias="InvocationHttpParameters"
    )
    connectivity_parameters: Optional[ConnectivityResourceParameters] = Field(
        default=UNSET, alias="ConnectivityParameters"
    )


class UpdateConnectionAuthRequestParametersDict(TypedDict):
    basic_auth_parameters: NotRequired[UpdateConnectionBasicAuthRequestParametersDict]
    o_auth_parameters: NotRequired[UpdateConnectionOAuthRequestParametersDict]
    api_key_auth_parameters: NotRequired[UpdateConnectionApiKeyAuthRequestParametersDict]
    invocation_http_parameters: NotRequired[ConnectionHttpParametersDict]
    connectivity_parameters: NotRequired[ConnectivityResourceParametersDict]
