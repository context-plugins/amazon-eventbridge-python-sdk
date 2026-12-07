from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeApiDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeApiDestinationError:
    def map(self, status_code: int, content: bytes) -> DescribeApiDestinationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_api_destination_error_mapper: Final[
    ErrorMapper[DescribeApiDestinationErrorBody]
] = _DescribeApiDestinationError()
