from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_sync_parameters import AppSyncParameters, AppSyncParametersDict
from .batch_parameters import BatchParameters, BatchParametersDict
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict
from .ecs_parameters import EcsParameters, EcsParametersDict
from .http_parameters import HttpParameters, HttpParametersDict
from .input_transformer import InputTransformer, InputTransformerDict
from .kinesis_parameters import KinesisParameters, KinesisParametersDict
from .redshift_data_parameters import RedshiftDataParameters, RedshiftDataParametersDict
from .retry_policy import RetryPolicy, RetryPolicyDict
from .run_command_parameters import RunCommandParameters, RunCommandParametersDict
from .sage_maker_pipeline_parameters import SageMakerPipelineParameters, SageMakerPipelineParametersDict
from .sqs_parameters import SqsParameters, SqsParametersDict


class Target(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID of the target within the specified rule. Use this ID to reference the target when updating the rule. We
    recommend using a memorable and unique string."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the target."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role to be used for this target when the rule is triggered. If one rule
    triggers multiple targets, you can use a different IAM role for each target."""

    input: Optional[str] = Field(default=UNSET, alias="Input")
    """Valid JSON text passed to the target. In this case, nothing from the event itself is passed to the target. For
    more information, see The JavaScript Object Notation (JSON) Data Interchange Format."""

    input_path: Optional[str] = Field(default=UNSET, alias="InputPath")
    """The value of the JSONPath that is used for extracting part of the matched event when passing it to the target.
    You may use JSON dot notation or bracket notation. For more information about JSON paths, see JSONPath."""

    input_transformer: Optional[InputTransformer] = Field(default=UNSET, alias="InputTransformer")
    kinesis_parameters: Optional[KinesisParameters] = Field(default=UNSET, alias="KinesisParameters")
    run_command_parameters: Optional[RunCommandParameters] = Field(default=UNSET, alias="RunCommandParameters")
    ecs_parameters: Optional[EcsParameters] = Field(default=UNSET, alias="EcsParameters")
    batch_parameters: Optional[BatchParameters] = Field(default=UNSET, alias="BatchParameters")
    sqs_parameters: Optional[SqsParameters] = Field(default=UNSET, alias="SqsParameters")
    http_parameters: Optional[HttpParameters] = Field(default=UNSET, alias="HttpParameters")
    redshift_data_parameters: Optional[RedshiftDataParameters] = Field(default=UNSET, alias="RedshiftDataParameters")
    sage_maker_pipeline_parameters: Optional[SageMakerPipelineParameters] = Field(
        default=UNSET, alias="SageMakerPipelineParameters"
    )
    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    retry_policy: Optional[RetryPolicy] = Field(default=UNSET, alias="RetryPolicy")
    app_sync_parameters: Optional[AppSyncParameters] = Field(default=UNSET, alias="AppSyncParameters")


class TargetDict(TypedDict):
    id: str
    arn: str
    role_arn: NotRequired[str]
    input: NotRequired[str]
    input_path: NotRequired[str]
    input_transformer: NotRequired[InputTransformerDict]
    kinesis_parameters: NotRequired[KinesisParametersDict]
    run_command_parameters: NotRequired[RunCommandParametersDict]
    ecs_parameters: NotRequired[EcsParametersDict]
    batch_parameters: NotRequired[BatchParametersDict]
    sqs_parameters: NotRequired[SqsParametersDict]
    http_parameters: NotRequired[HttpParametersDict]
    redshift_data_parameters: NotRequired[RedshiftDataParametersDict]
    sage_maker_pipeline_parameters: NotRequired[SageMakerPipelineParametersDict]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    retry_policy: NotRequired[RetryPolicyDict]
    app_sync_parameters: NotRequired[AppSyncParametersDict]
