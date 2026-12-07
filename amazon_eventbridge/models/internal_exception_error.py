from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InternalExceptionErrorDict(TypedDict):
    message: NotRequired[str]
