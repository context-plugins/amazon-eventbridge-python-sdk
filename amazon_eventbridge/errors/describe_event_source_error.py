from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventSourceError:
    def map(self, status_code: int, content: bytes) -> DescribeEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_source_error_mapper: Final[ErrorMapper[DescribeEventSourceErrorBody]] = _DescribeEventSourceError()
