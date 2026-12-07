from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .log_config import LogConfig, LogConfigDict


class DescribeEventBusResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event bus. Currently, this is always default."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the account permitted to write events to the current account."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event bus description."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one
    has been specified. For more information, see Data encryption in EventBridge in the Amazon EventBridge User
    Guide."""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy that enables the external account to send events to your account."""

    log_config: Optional[LogConfig] = Field(default=UNSET, alias="LogConfig")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the event bus was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time the event bus was last modified."""

    managed_by: Optional[str] = Field(default=UNSET, alias="ManagedBy")
    """If the event bus was created on behalf of your account by an Amazon Web Services service, this field displays the
    principal name of the service that created the event bus."""


class DescribeEventBusResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    policy: NotRequired[str]
    log_config: NotRequired[LogConfigDict]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    managed_by: NotRequired[str]
