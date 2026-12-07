from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_http_parameters import ConnectionHttpParameters, ConnectionHttpParametersDict
from .create_connection_o_auth_client_request_parameters import (
    CreateConnectionOAuthClientRequestParameters,
    CreateConnectionOAuthClientRequestParametersDict,
)
from .enums.http_method_create_connection_o_auth_request_parameters import (
    HttpMethodCreateConnectionOAuthRequestParametersOrStr,
)


class CreateConnectionOAuthRequestParameters(SdkBaseModel):
    client_parameters: CreateConnectionOAuthClientRequestParameters = Field(alias="ClientParameters")
    authorization_endpoint: str = Field(alias="AuthorizationEndpoint")
    """The URL to the authorization endpoint when OAuth is specified as the authorization type."""

    http_method: HttpMethodCreateConnectionOAuthRequestParametersOrStr = Field(alias="HttpMethod")
    """The method to use for the authorization request."""

    o_auth_http_parameters: Optional[ConnectionHttpParameters] = Field(default=UNSET, alias="OAuthHttpParameters")


class CreateConnectionOAuthRequestParametersDict(TypedDict):
    client_parameters: CreateConnectionOAuthClientRequestParametersDict
    authorization_endpoint: str
    http_method: HttpMethodCreateConnectionOAuthRequestParametersOrStr
    o_auth_http_parameters: NotRequired[ConnectionHttpParametersDict]
