from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteArchive(str, Enum):
    AWS_EVENTS_DELETE_ARCHIVE = "AWSEvents.DeleteArchive"

    __str__ = str.__str__


XAmzTargetDeleteArchiveOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteArchive | str, open_enum_validator(XAmzTargetDeleteArchive)
]
