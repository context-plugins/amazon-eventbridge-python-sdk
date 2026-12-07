from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteArchiveRequest(SdkBaseModel):
    archive_name: str = Field(alias="ArchiveName")
    """The name of the archive to delete."""


class DeleteArchiveRequestDict(TypedDict):
    archive_name: str
