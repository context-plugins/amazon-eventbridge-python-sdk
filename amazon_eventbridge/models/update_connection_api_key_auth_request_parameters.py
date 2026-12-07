from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectionApiKeyAuthRequestParameters(SdkBaseModel):
    api_key_name: Optional[str] = Field(default=UNSET, alias="ApiKeyName")
    """The name of the API key to use for authorization."""

    api_key_value: Optional[str] = Field(default=UNSET, alias="ApiKeyValue")
    """The value associated with the API key to use for authorization."""


class UpdateConnectionApiKeyAuthRequestParametersDict(TypedDict):
    api_key_name: NotRequired[str]
    api_key_value: NotRequired[str]
