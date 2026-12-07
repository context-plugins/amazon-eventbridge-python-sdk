from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListArchives(str, Enum):
    AWS_EVENTS_LIST_ARCHIVES = "AWSEvents.ListArchives"

    __str__ = str.__str__


XAmzTargetListArchivesOrStr: TypeAlias = Annotated[
    XAmzTargetListArchives | str, open_enum_validator(XAmzTargetListArchives)
]
