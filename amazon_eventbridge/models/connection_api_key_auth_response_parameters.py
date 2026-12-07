from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionApiKeyAuthResponseParameters(SdkBaseModel):
    api_key_name: Optional[str] = Field(default=UNSET, alias="ApiKeyName")
    """The name of the header to use for the APIKeyValue used for authorization."""


class ConnectionApiKeyAuthResponseParametersDict(TypedDict):
    api_key_name: NotRequired[str]
