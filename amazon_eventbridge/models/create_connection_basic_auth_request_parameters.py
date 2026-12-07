from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateConnectionBasicAuthRequestParameters(SdkBaseModel):
    username: str = Field(alias="Username")
    """The user name to use for Basic authorization."""

    password: str = Field(alias="Password")
    """The password associated with the user name to use for Basic authorization."""


class CreateConnectionBasicAuthRequestParametersDict(TypedDict):
    username: str
    password: str
