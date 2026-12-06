from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRequestStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRequestStatusError:
    def map(self, status_code: int, content: bytes) -> GetRequestStatusErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_request_status_error_mapper: Final[ErrorMapper[GetRequestStatusErrorBody]] = _GetRequestStatusError()
