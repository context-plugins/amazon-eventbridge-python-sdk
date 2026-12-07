from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateConnectionOAuthClientRequestParameters(SdkBaseModel):
    client_id: str = Field(alias="ClientID")
    """The client ID to use for OAuth authorization for the connection."""

    client_secret: str = Field(alias="ClientSecret")
    """The client secret associated with the client ID to use for OAuth authorization for the connection."""


class CreateConnectionOAuthClientRequestParametersDict(TypedDict):
    client_id: str
    client_secret: str
