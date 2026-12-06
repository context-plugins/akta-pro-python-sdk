from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetHeadcountTrendsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetHeadcountTrendsError:
    def map(self, status_code: int, content: bytes) -> GetHeadcountTrendsErrorBody:
        match status_code:
            case 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_headcount_trends_error_mapper: Final[ErrorMapper[GetHeadcountTrendsErrorBody]] = _GetHeadcountTrendsError()
