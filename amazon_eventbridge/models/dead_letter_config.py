from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeadLetterConfig(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the SQS queue specified as the target for the dead-letter queue."""


class DeadLetterConfigDict(TypedDict):
    arn: NotRequired[str]
