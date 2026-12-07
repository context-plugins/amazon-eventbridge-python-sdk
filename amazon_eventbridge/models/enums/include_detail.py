from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeDetail(str, Enum):
    """Whether EventBridge include detailed event information in the records it generates. Detailed data can be useful
    for troubleshooting and debugging. This information includes details of the event itself, as well as target details.
    For more information, see Including detail data in event bus logs in the EventBridge User Guide."""

    NONE = "NONE"
    FULL = "FULL"

    __str__ = str.__str__


IncludeDetailOrStr: TypeAlias = Annotated[IncludeDetail | str, open_enum_validator(IncludeDetail)]
