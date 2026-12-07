from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePartnerEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the partner event source. This name must be unique and must be in the format
    partner_name/event_namespace/event_name . The Amazon Web Services account that wants to use this partner event
    source must create a partner event bus with a name that matches the name of the partner event source."""

    account: str = Field(alias="Account")
    """The Amazon Web Services account ID that is permitted to create a matching partner event bus for this partner
    event source."""


class CreatePartnerEventSourceRequestDict(TypedDict):
    name: str
    account: str
