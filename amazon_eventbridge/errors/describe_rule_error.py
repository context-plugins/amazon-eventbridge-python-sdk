from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRuleError:
    def map(self, status_code: int, content: bytes) -> DescribeRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rule_error_mapper: Final[ErrorMapper[DescribeRuleErrorBody]] = _DescribeRuleError()
