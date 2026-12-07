from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectionOAuthClientRequestParameters(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="ClientID")
    """The client ID to use for OAuth authorization."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The client secret assciated with the client ID to use for OAuth authorization."""


class UpdateConnectionOAuthClientRequestParametersDict(TypedDict):
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
