from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListConnectionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListConnectionsError:
    def map(self, status_code: int, content: bytes) -> ListConnectionsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_connections_error_mapper: Final[ErrorMapper[ListConnectionsErrorBody]] = _ListConnectionsError()
