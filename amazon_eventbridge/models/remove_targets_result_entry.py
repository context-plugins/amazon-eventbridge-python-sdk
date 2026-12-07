from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveTargetsResultEntry(SdkBaseModel):
    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """The ID of the target."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code that indicates why the target removal failed. If the value is ConcurrentModificationException, too
    many requests were made at the same time."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message that explains why the target removal failed."""


class RemoveTargetsResultEntryDict(TypedDict):
    target_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
