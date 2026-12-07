from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionBasicAuthResponseParameters(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name to use for Basic authorization."""


class ConnectionBasicAuthResponseParametersDict(TypedDict):
    username: NotRequired[str]
