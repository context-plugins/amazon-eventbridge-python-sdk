from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePartnerEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePartnerEventSourceError:
    def map(self, status_code: int, content: bytes) -> DescribePartnerEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_partner_event_source_error_mapper: Final[
    ErrorMapper[DescribePartnerEventSourceErrorBody]
] = _DescribePartnerEventSourceError()
