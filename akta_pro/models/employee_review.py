from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .employee_reviews import EmployeeReviews, EmployeeReviewsDict


class EmployeeReview(SdkBaseModel):
    uuid: Optional[str] = UNSET
    """Company UUID."""

    employee_reviews: Optional[EmployeeReviews] = UNSET


class EmployeeReviewDict(TypedDict):
    uuid: NotRequired[str]
    employee_reviews: NotRequired[EmployeeReviewsDict]
