from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchType(str, Enum):
    """Specifies the launch type on which your task is running. The launch type that you specify here must match one of
    the launch type (compatibilities) of the target task. The FARGATE value is supported only in the Regions where
    Fargate with Amazon ECS is supported. For more information, see Fargate on Amazon ECS in the Amazon Elastic
    Container Service Developer Guide."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


LaunchTypeOrStr: TypeAlias = Annotated[LaunchType | str, open_enum_validator(LaunchType)]
