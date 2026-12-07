from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestEventPatternRequest(SdkBaseModel):
    event_pattern: str = Field(alias="EventPattern")
    """The event pattern. For more information, see Events and Event Patterns in the Amazon EventBridge User Guide ."""

    event: str = Field(alias="Event")
    """The event, in JSON format, to test against the event pattern. The JSON must follow the format specified in Amazon
    Web Services Events, and the following fields are mandatory: id account source time region resources detail-type"""


class TestEventPatternRequestDict(TypedDict):
    event_pattern: str
    event: str
