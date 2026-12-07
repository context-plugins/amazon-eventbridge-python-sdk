from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InputTransformer(SdkBaseModel):
    input_paths_map: Optional[dict[str, str]] = Field(default=UNSET, alias="InputPathsMap")
    """Map of JSON paths to be extracted from the event. You can then insert these in the template in InputTemplate to
    produce the output you want to be sent to the target. InputPathsMap is an array key-value pairs, where each value is
    a valid JSON path. You can have as many as 100 key-value pairs. You must use JSON dot notation, not bracket
    notation. The keys cannot start with "Amazon Web Services."
    """

    input_template: str = Field(alias="InputTemplate")
    """Input template where you specify placeholders that will be filled with the values of the keys from InputPathsMap
    to customize the data sent to the target. Enclose each InputPathsMaps value in brackets: value> If InputTemplate is
    a JSON object (surrounded by curly braces), the following restrictions apply: The placeholder cannot be used as an
    object key. The following example shows the syntax for using InputPathsMap and InputTemplate. "InputTransformer": {
    "InputPathsMap": {"instance": "$.detail.instance","status": "$.detail.status"}, "InputTemplate": " is in state " }
    To have the InputTemplate"""


class InputTransformerDict(TypedDict):
    input_paths_map: NotRequired[dict[str, str]]
    input_template: str
