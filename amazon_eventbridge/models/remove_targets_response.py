from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remove_targets_result_entry import RemoveTargetsResultEntry, RemoveTargetsResultEntryDict


class RemoveTargetsResponse(SdkBaseModel):
    failed_entry_count: Optional[int] = Field(default=UNSET, alias="FailedEntryCount")
    """The number of failed entries."""

    failed_entries: Optional[list[RemoveTargetsResultEntry]] = Field(default=UNSET, alias="FailedEntries")
    """The failed target entries."""


class RemoveTargetsResponseDict(TypedDict):
    failed_entry_count: NotRequired[int]
    failed_entries: NotRequired[list[RemoveTargetsResultEntryDict]]
