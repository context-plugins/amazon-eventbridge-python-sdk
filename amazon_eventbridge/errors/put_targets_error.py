from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutTargetsError:
    def map(self, status_code: int, content: bytes) -> PutTargetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_targets_error_mapper: Final[ErrorMapper[PutTargetsErrorBody]] = _PutTargetsError()
