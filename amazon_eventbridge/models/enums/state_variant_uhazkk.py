from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVariantUhazkk(str, Enum):
    """The state of the archive."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


StateVariantUhazkkOrStr: TypeAlias = Annotated[StateVariantUhazkk | str, open_enum_validator(StateVariantUhazkk)]
