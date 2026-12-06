from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_review import ProductReview, ProductReviewDict


class DataAktaProReviewsApi(SdkBaseModel):
    uuid: Optional[str] = UNSET
    product_reviews: Optional[list[ProductReview]] = UNSET


class DataAktaProReviewsApiDict(TypedDict):
    uuid: NotRequired[str]
    product_reviews: NotRequired[list[ProductReviewDict]]
