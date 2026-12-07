from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestEventPatternResponse(SdkBaseModel):
    result: Optional[bool] = Field(default=UNSET, alias="Result")
    """Indicates whether the event matches the event pattern."""


class TestEventPatternResponseDict(TypedDict):
    result: NotRequired[bool]
