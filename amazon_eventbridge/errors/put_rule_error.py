from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRuleError:
    def map(self, status_code: int, content: bytes) -> PutRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_rule_error_mapper: Final[ErrorMapper[PutRuleErrorBody]] = _PutRuleError()
