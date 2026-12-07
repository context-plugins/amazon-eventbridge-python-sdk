from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionOAuthClientResponseParameters(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="ClientID")
    """The client ID associated with the response to the connection request."""


class ConnectionOAuthClientResponseParametersDict(TypedDict):
    client_id: NotRequired[str]
