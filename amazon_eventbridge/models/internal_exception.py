from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalException(SdkBaseModel):
    message: Optional[str] = UNSET


class InternalExceptionDict(TypedDict):
    message: NotRequired[str]
