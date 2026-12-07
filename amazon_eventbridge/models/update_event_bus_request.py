from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .log_config import LogConfig, LogConfigDict


class UpdateEventBusRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event bus."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias,
    or key alias ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services
    owned key to encrypt events on the event bus. For more information, see Identify and view keys in the Key Management
    Service Developer Guide. Schema discovery is not supported for event buses encrypted using a customer managed key.
    EventBridge returns an er"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event bus description."""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    log_config: Optional[LogConfig] = Field(default=UNSET, alias="LogConfig")


class UpdateEventBusRequestDict(TypedDict):
    name: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    description: NotRequired[str]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    log_config: NotRequired[LogConfigDict]
