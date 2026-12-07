from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .put_targets_result_entry import PutTargetsResultEntry, PutTargetsResultEntryDict


class PutTargetsResponse(SdkBaseModel):
    failed_entry_count: Optional[int] = Field(default=UNSET, alias="FailedEntryCount")
    """The number of failed entries."""

    failed_entries: Optional[list[PutTargetsResultEntry]] = Field(default=UNSET, alias="FailedEntries")
    """The failed target entries."""


class PutTargetsResponseDict(TypedDict):
    failed_entry_count: NotRequired[int]
    failed_entries: NotRequired[list[PutTargetsResultEntryDict]]
