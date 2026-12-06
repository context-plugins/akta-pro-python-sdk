from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_akta_pro_reviews_api import DataAktaProReviewsApi, DataAktaProReviewsApiDict


class V1CompanyProductReviewsResponse(SdkBaseModel):
    data: Optional[DataAktaProReviewsApi] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyProductReviewsResponseDict(TypedDict):
    data: NotRequired[DataAktaProReviewsApiDict]
    limit: NotRequired[int]
    offset: NotRequired[int]
    credits_consumed: NotRequired[float]
