from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EventBus(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event bus."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the event bus."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event bus description."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The permissions policy of the event bus, describing which other Amazon Web Services accounts can write events to
    this event bus."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the event bus was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time the event bus was last modified."""

    managed_by: Optional[str] = Field(default=UNSET, alias="ManagedBy")
    """If the event bus was created on behalf of your account by an Amazon Web Services service, this field displays the
    principal name of the service that created the event bus."""


class EventBusDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    policy: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    managed_by: NotRequired[str]
