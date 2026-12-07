from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
