from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .run_command_target import RunCommandTarget, RunCommandTargetDict


class RunCommandParameters(SdkBaseModel):
    run_command_targets: list[RunCommandTarget] = Field(alias="RunCommandTargets")
    """Currently, we support including only one RunCommandTarget block, which specifies either an array of InstanceIds
    or a tag."""


class RunCommandParametersDict(TypedDict):
    run_command_targets: list[RunCommandTargetDict]
