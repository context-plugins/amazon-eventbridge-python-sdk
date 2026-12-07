from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpParameters(SdkBaseModel):
    path_parameter_values: Optional[list[str]] = Field(default=UNSET, alias="PathParameterValues")
    """The path parameter values to be used to populate API Gateway API or EventBridge ApiDestination path wildcards
    ("*")."""

    header_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="HeaderParameters")
    """The headers that need to be sent as part of request invoking the API Gateway API or EventBridge
    ApiDestination."""

    query_string_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="QueryStringParameters")
    """The query string keys/values that need to be sent as part of request invoking the API Gateway API or EventBridge
    ApiDestination."""


class HttpParametersDict(TypedDict):
    path_parameter_values: NotRequired[list[str]]
    header_parameters: NotRequired[dict[str, str]]
    query_string_parameters: NotRequired[dict[str, str]]
