from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_array_properties import BatchArrayProperties, BatchArrayPropertiesDict
from .batch_retry_strategy import BatchRetryStrategy, BatchRetryStrategyDict


class BatchParameters(SdkBaseModel):
    job_definition: str = Field(alias="JobDefinition")
    """The ARN or name of the job definition to use if the event target is an Batch job. This job definition must
    already exist."""

    job_name: str = Field(alias="JobName")
    """The name to use for this execution of the job, if the target is an Batch job."""

    array_properties: Optional[BatchArrayProperties] = Field(default=UNSET, alias="ArrayProperties")
    retry_strategy: Optional[BatchRetryStrategy] = Field(default=UNSET, alias="RetryStrategy")


class BatchParametersDict(TypedDict):
    job_definition: str
    job_name: str
    array_properties: NotRequired[BatchArrayPropertiesDict]
    retry_strategy: NotRequired[BatchRetryStrategyDict]
