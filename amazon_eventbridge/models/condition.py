from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Condition(SdkBaseModel):
    type_: str = Field(alias="Type")
    """Specifies the type of condition. Currently the only supported value is StringEquals."""

    key: str = Field(alias="Key")
    """Specifies the key for the condition. Currently the only supported key is aws:PrincipalOrgID."""

    value: str = Field(alias="Value")
    """Specifies the value for the key. Currently, this must be the ID of the organization."""


class ConditionDict(TypedDict):
    type_: str
    key: str
    value: str
