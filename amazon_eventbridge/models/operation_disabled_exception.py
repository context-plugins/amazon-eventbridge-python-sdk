from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperationDisabledException(SdkBaseModel):
    message: Optional[str] = UNSET


class OperationDisabledExceptionDict(TypedDict):
    message: NotRequired[str]
