from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of tag keys and values associated with the resource you specified"""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
