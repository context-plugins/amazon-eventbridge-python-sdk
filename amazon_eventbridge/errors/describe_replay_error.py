from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplayError:
    def map(self, status_code: int, content: bytes) -> DescribeReplayErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replay_error_mapper: Final[ErrorMapper[DescribeReplayErrorBody]] = _DescribeReplayError()
