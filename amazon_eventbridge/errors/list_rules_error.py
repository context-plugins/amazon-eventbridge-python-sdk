from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRulesError:
    def map(self, status_code: int, content: bytes) -> ListRulesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rules_error_mapper: Final[ErrorMapper[ListRulesErrorBody]] = _ListRulesError()
