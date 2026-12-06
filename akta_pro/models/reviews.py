from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .employee_review_item import EmployeeReviewItem, EmployeeReviewItemDict


class Reviews(SdkBaseModel):
    data: Optional[list[EmployeeReviewItem]] = UNSET
    total: Optional[int] = UNSET
    """Total number of reviews available for the company across all providers."""

    total_by_provider: Optional[dict[str, Any]] = UNSET
    """Total review count broken down by provider."""


class ReviewsDict(TypedDict):
    data: NotRequired[list[EmployeeReviewItemDict]]
    total: NotRequired[int]
    total_by_provider: NotRequired[dict[str, Any]]
