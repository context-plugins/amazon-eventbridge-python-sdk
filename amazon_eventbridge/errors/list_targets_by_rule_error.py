from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTargetsByRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTargetsByRuleError:
    def map(self, status_code: int, content: bytes) -> ListTargetsByRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_targets_by_rule_error_mapper: Final[ErrorMapper[ListTargetsByRuleErrorBody]] = _ListTargetsByRuleError()
