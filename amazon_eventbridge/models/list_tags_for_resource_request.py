from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the EventBridge resource for which you want to view tags."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
