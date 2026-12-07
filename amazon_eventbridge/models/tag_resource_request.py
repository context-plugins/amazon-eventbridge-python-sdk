from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the EventBridge resource that you're adding tags to."""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of key-value pairs to associate with the resource."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
