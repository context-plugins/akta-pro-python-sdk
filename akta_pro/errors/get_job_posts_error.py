from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetJobPostsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetJobPostsError:
    def map(self, status_code: int, content: bytes) -> GetJobPostsErrorBody:
        match status_code:
            case 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_job_posts_error_mapper: Final[ErrorMapper[GetJobPostsErrorBody]] = _GetJobPostsError()
