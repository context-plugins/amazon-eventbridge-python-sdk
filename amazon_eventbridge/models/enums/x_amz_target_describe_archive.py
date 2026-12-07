from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeArchive(str, Enum):
    AWS_EVENTS_DESCRIBE_ARCHIVE = "AWSEvents.DescribeArchive"

    __str__ = str.__str__


XAmzTargetDescribeArchiveOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeArchive | str, open_enum_validator(XAmzTargetDescribeArchive)
]
