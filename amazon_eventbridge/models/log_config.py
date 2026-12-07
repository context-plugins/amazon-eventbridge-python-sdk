from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_detail import IncludeDetailOrStr
from .enums.level import LevelOrStr


class LogConfig(SdkBaseModel):
    include_detail: Optional[IncludeDetailOrStr] = Field(default=UNSET, alias="IncludeDetail")
    """Whether EventBridge include detailed event information in the records it generates. Detailed data can be useful
    for troubleshooting and debugging. This information includes details of the event itself, as well as target details.
    For more information, see Including detail data in event bus logs in the EventBridge User Guide."""

    level: Optional[LevelOrStr] = Field(default=UNSET, alias="Level")
    """The level of logging detail to include. This applies to all log destinations for the event bus. For more
    information, see Specifying event bus log level in the EventBridge User Guide."""


class LogConfigDict(TypedDict):
    include_detail: NotRequired[IncludeDetailOrStr]
    level: NotRequired[LevelOrStr]
