from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .log_config import LogConfig, LogConfigDict


class CreateEventBusResponse(SdkBaseModel):
    event_bus_arn: Optional[str] = Field(default=UNSET, alias="EventBusArn")
    """The ARN of the new event bus."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event bus description."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one
    has been specified. For more information, see Data encryption in EventBridge in the Amazon EventBridge User
    Guide."""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    log_config: Optional[LogConfig] = Field(default=UNSET, alias="LogConfig")


class CreateEventBusResponseDict(TypedDict):
    event_bus_arn: NotRequired[str]
    description: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    log_config: NotRequired[LogConfigDict]
