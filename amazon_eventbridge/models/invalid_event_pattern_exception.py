from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidEventPatternException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidEventPatternExceptionDict(TypedDict):
    message: NotRequired[str]
