from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRuleNamesByTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRuleNamesByTargetError:
    def map(self, status_code: int, content: bytes) -> ListRuleNamesByTargetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rule_names_by_target_error_mapper: Final[
    ErrorMapper[ListRuleNamesByTargetErrorBody]
] = _ListRuleNamesByTargetError()
