from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetProductReviewsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetProductReviewsError:
    def map(self, status_code: int, content: bytes) -> GetProductReviewsErrorBody:
        match status_code:
            case 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_product_reviews_error_mapper: Final[ErrorMapper[GetProductReviewsErrorBody]] = _GetProductReviewsError()
