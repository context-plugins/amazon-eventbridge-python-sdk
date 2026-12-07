from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
