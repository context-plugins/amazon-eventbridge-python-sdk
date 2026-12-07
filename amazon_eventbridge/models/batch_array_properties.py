from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchArrayProperties(SdkBaseModel):
    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the array, if this is an array batch job. Valid values are integers between 2 and 10,000."""


class BatchArrayPropertiesDict(TypedDict):
    size: NotRequired[int]
