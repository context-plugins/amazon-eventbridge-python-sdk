from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssignPublicIp(str, Enum):
    """Specifies whether the task's elastic network interface receives a public IP address. You can specify ENABLED only
    when LaunchType in EcsParameters is set to FARGATE."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AssignPublicIpOrStr: TypeAlias = Annotated[AssignPublicIp | str, open_enum_validator(AssignPublicIp)]
