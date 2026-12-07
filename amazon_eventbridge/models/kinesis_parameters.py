from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisParameters(SdkBaseModel):
    partition_key_path: str = Field(alias="PartitionKeyPath")
    """The JSON path to be extracted from the event and used as the partition key. For more information, see Amazon
    Kinesis Streams Key Concepts in the Amazon Kinesis Streams Developer Guide."""


class KinesisParametersDict(TypedDict):
    partition_key_path: str
