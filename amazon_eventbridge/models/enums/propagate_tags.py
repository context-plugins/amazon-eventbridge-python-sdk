from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTags(str, Enum):
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use the TagResource API action."""

    TASK_DEFINITION = "TASK_DEFINITION"

    __str__ = str.__str__


PropagateTagsOrStr: TypeAlias = Annotated[PropagateTags | str, open_enum_validator(PropagateTags)]
