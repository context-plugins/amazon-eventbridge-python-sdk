from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RunCommandTarget(SdkBaseModel):
    key: str = Field(alias="Key")
    """Can be either tag: tag-key or InstanceIds."""

    values: list[str] = Field(alias="Values")
    """If Key is tag: tag-key, Values is a list of tag values. If Key is InstanceIds, Values is a list of Amazon EC2
    instance IDs."""


class RunCommandTargetDict(TypedDict):
    key: str
    values: list[str]
