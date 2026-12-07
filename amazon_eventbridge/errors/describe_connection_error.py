from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConnectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConnectionError:
    def map(self, status_code: int, content: bytes) -> DescribeConnectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_connection_error_mapper: Final[ErrorMapper[DescribeConnectionErrorBody]] = _DescribeConnectionError()
