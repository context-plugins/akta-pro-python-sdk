from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSocialPostsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSocialPostsError:
    def map(self, status_code: int, content: bytes) -> GetSocialPostsErrorBody:
        match status_code:
            case 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_social_posts_error_mapper: Final[ErrorMapper[GetSocialPostsErrorBody]] = _GetSocialPostsError()
