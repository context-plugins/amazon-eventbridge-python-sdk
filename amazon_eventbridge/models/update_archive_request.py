from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateArchiveRequest(SdkBaseModel):
    archive_name: str = Field(alias="ArchiveName")
    """The name of the archive to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the archive."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The event pattern to use to filter events sent to the archive."""

    retention_days: Optional[int] = Field(default=UNSET, alias="RetentionDays")
    """The number of days to retain events in the archive."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key
    alias ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned
    key to encrypt the archive. For more information, see Identify and view keys in the Key Management Service Developer
    Guide. If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we
    strongly recommend you also speci"""


class UpdateArchiveRequestDict(TypedDict):
    archive_name: str
    description: NotRequired[str]
    event_pattern: NotRequired[str]
    retention_days: NotRequired[int]
    kms_key_identifier: NotRequired[str]
