from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionHeaderParameter(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for the parameter."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value associated with the key."""

    is_value_secret: Optional[bool] = Field(default=UNSET, alias="IsValueSecret")
    """Specifies whether the value is a secret."""


class ConnectionHeaderParameterDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    is_value_secret: NotRequired[bool]
