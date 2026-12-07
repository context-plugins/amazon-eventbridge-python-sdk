from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventBusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventBusError:
    def map(self, status_code: int, content: bytes) -> DescribeEventBusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_bus_error_mapper: Final[ErrorMapper[DescribeEventBusErrorBody]] = _DescribeEventBusError()
