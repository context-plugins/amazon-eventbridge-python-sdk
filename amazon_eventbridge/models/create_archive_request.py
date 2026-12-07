from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateArchiveRequest(SdkBaseModel):
    archive_name: str = Field(alias="ArchiveName")
    """The name for the archive to create."""

    event_source_arn: str = Field(alias="EventSourceArn")
    """The ARN of the event bus that sends events to the archive."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the archive."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """An event pattern to use to filter events sent to the archive."""

    retention_days: Optional[int] = Field(default=UNSET, alias="RetentionDays")
    """The number of days to retain events for. Default value is 0. If set to 0, events are retained indefinitely"""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key
    alias ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned
    key to encrypt the archive. For more information, see Identify and view keys in the Key Management Service Developer
    Guide. If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we
    strongly recommend you also speci"""


class CreateArchiveRequestDict(TypedDict):
    archive_name: str
    event_source_arn: str
    description: NotRequired[str]
    event_pattern: NotRequired[str]
    retention_days: NotRequired[int]
    kms_key_identifier: NotRequired[str]
