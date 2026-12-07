from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchRetryStrategy(SdkBaseModel):
    attempts: Optional[int] = Field(default=UNSET, alias="Attempts")
    """The number of times to attempt to retry, if the job fails. Valid values are 1–10."""


class BatchRetryStrategyDict(TypedDict):
    attempts: NotRequired[int]
