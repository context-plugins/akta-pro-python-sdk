from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .employee_review import EmployeeReview, EmployeeReviewDict


class V1CompanyEmployeeReviewsResponse(SdkBaseModel):
    data: Optional[EmployeeReview] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyEmployeeReviewsResponseDict(TypedDict):
    data: NotRequired[EmployeeReviewDict]
    limit: NotRequired[int]
    offset: NotRequired[int]
    credits_consumed: NotRequired[float]
