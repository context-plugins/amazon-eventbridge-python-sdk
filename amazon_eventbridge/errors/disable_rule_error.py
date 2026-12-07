from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableRuleError:
    def map(self, status_code: int, content: bytes) -> DisableRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_rule_error_mapper: Final[ErrorMapper[DisableRuleErrorBody]] = _DisableRuleError()
