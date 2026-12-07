from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableRuleError:
    def map(self, status_code: int, content: bytes) -> EnableRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_rule_error_mapper: Final[ErrorMapper[EnableRuleErrorBody]] = _EnableRuleError()
