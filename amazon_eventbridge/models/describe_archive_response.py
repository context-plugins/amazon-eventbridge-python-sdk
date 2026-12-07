from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_variant_uhazkk import StateVariantUhazkkOrStr


class DescribeArchiveResponse(SdkBaseModel):
    archive_arn: Optional[str] = Field(default=UNSET, alias="ArchiveArn")
    """The ARN of the archive."""

    archive_name: Optional[str] = Field(default=UNSET, alias="ArchiveName")
    """The name of the archive."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the event source associated with the archive."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the archive."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The event pattern used to filter events sent to the archive."""

    state: Optional[StateVariantUhazkkOrStr] = Field(default=UNSET, alias="State")
    """The state of the archive."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the archive is in the state."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use to encrypt this archive, if one has been
    specified. For more information, see Encrypting archives in the Amazon EventBridge User Guide."""

    retention_days: Optional[int] = Field(default=UNSET, alias="RetentionDays")
    """The number of days to retain events for in the archive."""

    size_bytes: Optional[int] = Field(default=UNSET, alias="SizeBytes")
    """The size of the archive in bytes."""

    event_count: Optional[int] = Field(default=UNSET, alias="EventCount")
    """The number of events in the archive."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the archive was created."""


class DescribeArchiveResponseDict(TypedDict):
    archive_arn: NotRequired[str]
    archive_name: NotRequired[str]
    event_source_arn: NotRequired[str]
    description: NotRequired[str]
    event_pattern: NotRequired[str]
    state: NotRequired[StateVariantUhazkkOrStr]
    state_reason: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    retention_days: NotRequired[int]
    size_bytes: NotRequired[int]
    event_count: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
