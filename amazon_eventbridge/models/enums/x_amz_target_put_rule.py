from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRule(str, Enum):
    AWS_EVENTS_PUT_RULE = "AWSEvents.PutRule"

    __str__ = str.__str__


XAmzTargetPutRuleOrStr: TypeAlias = Annotated[XAmzTargetPutRule | str, open_enum_validator(XAmzTargetPutRule)]
