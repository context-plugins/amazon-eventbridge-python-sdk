from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateConnectionApiKeyAuthRequestParameters(SdkBaseModel):
    api_key_name: str = Field(alias="ApiKeyName")
    """The name of the API key to use for authorization."""

    api_key_value: str = Field(alias="ApiKeyValue")
    """The value for the API key to use for authorization."""


class CreateConnectionApiKeyAuthRequestParametersDict(TypedDict):
    api_key_name: str
    api_key_value: str
