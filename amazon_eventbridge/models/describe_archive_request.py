from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeArchiveRequest(SdkBaseModel):
    archive_name: str = Field(alias="ArchiveName")
    """The name of the archive to retrieve."""


class DescribeArchiveRequestDict(TypedDict):
    archive_name: str
