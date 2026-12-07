from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateArchive(str, Enum):
    AWS_EVENTS_UPDATE_ARCHIVE = "AWSEvents.UpdateArchive"

    __str__ = str.__str__


XAmzTargetUpdateArchiveOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateArchive | str, open_enum_validator(XAmzTargetUpdateArchive)
]
