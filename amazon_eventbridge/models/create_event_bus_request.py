from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .log_config import LogConfig, LogConfigDict
from .tag_model import TagModel, TagModelDict


class CreateEventBusRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the new event bus. Custom event bus names can't contain the / character, but you can use the /
    character in partner event bus names. In addition, for partner event buses, the name must exactly match the name of
    the partner event source that this event bus is matched to. You can't use the name default for a custom event bus,
    as this name is already used for your account's default event bus."""

    event_source_name: Optional[str] = Field(default=UNSET, alias="EventSourceName")
    """If you are creating a partner event bus, this specifies the partner event source that the new event bus will be
    matched with."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event bus description."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias,
    or key alias ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services
    owned key to encrypt events on the event bus. For more information, see Identify and view keys in the Key Management
    Service Developer Guide. Schema discovery is not supported for event buses encrypted using a customer managed key.
    EventBridge returns an er"""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    log_config: Optional[LogConfig] = Field(default=UNSET, alias="LogConfig")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to associate with the event bus."""


class CreateEventBusRequestDict(TypedDict):
    name: str
    event_source_name: NotRequired[str]
    description: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    log_config: NotRequired[LogConfigDict]
    tags: NotRequired[list[TagModelDict]]
