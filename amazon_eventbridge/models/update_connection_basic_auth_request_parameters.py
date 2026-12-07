from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectionBasicAuthRequestParameters(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name to use for Basic authorization."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password associated with the user name to use for Basic authorization."""


class UpdateConnectionBasicAuthRequestParametersDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
