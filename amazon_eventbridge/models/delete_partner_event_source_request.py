from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePartnerEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the event source to delete."""

    account: str = Field(alias="Account")
    """The Amazon Web Services account ID of the Amazon Web Services customer that the event source was created for."""


class DeletePartnerEventSourceRequestDict(TypedDict):
    name: str
    account: str
