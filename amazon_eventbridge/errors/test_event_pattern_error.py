from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestEventPatternErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestEventPatternError:
    def map(self, status_code: int, content: bytes) -> TestEventPatternErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_event_pattern_error_mapper: Final[ErrorMapper[TestEventPatternErrorBody]] = _TestEventPatternError()
