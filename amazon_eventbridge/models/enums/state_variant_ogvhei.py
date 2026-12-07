from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVariantOgvhei(str, Enum):
    """The state of the replay."""

    STARTING = "STARTING"
    RUNNING = "RUNNING"
    CANCELLING = "CANCELLING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateVariantOgvheiOrStr: TypeAlias = Annotated[StateVariantOgvhei | str, open_enum_validator(StateVariantOgvhei)]
