from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_body_parameter import ConnectionBodyParameter, ConnectionBodyParameterDict
from .connection_header_parameter import ConnectionHeaderParameter, ConnectionHeaderParameterDict
from .connection_query_string_parameter import ConnectionQueryStringParameter, ConnectionQueryStringParameterDict


class ConnectionHttpParameters(SdkBaseModel):
    header_parameters: Optional[list[ConnectionHeaderParameter]] = Field(default=UNSET, alias="HeaderParameters")
    """Any additional header parameters for the connection."""

    query_string_parameters: Optional[list[ConnectionQueryStringParameter]] = Field(
        default=UNSET, alias="QueryStringParameters"
    )
    """Any additional query string parameters for the connection."""

    body_parameters: Optional[list[ConnectionBodyParameter]] = Field(default=UNSET, alias="BodyParameters")
    """Any additional body string parameters for the connection."""


class ConnectionHttpParametersDict(TypedDict):
    header_parameters: NotRequired[list[ConnectionHeaderParameterDict]]
    query_string_parameters: NotRequired[list[ConnectionQueryStringParameterDict]]
    body_parameters: NotRequired[list[ConnectionBodyParameterDict]]
