from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventBus2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventBus2Error:
    def map(self, status_code: int, content: bytes) -> DescribeEventBus2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_bus2_error_mapper: Final[ErrorMapper[DescribeEventBus2ErrorBody]] = _DescribeEventBus2Error()
