from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionQueryStringParameter(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for a query string parameter."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value associated with the key for the query string parameter."""

    is_value_secret: Optional[bool] = Field(default=UNSET, alias="IsValueSecret")
    """Specifies whether the value is secret."""


class ConnectionQueryStringParameterDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    is_value_secret: NotRequired[bool]
