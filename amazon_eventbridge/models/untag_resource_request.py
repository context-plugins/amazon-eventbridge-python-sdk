from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the EventBridge resource from which you are removing tags."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The list of tag keys to remove from the resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
