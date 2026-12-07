from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutRuleResponse(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""


class PutRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
