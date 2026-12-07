from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartReplayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartReplayError:
    def map(self, status_code: int, content: bytes) -> StartReplayErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_replay_error_mapper: Final[ErrorMapper[StartReplayErrorBody]] = _StartReplayError()
