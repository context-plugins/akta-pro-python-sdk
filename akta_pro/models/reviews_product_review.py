from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_review_item import ProductReviewItem, ProductReviewItemDict


class ReviewsProductReview(SdkBaseModel):
    """Reviews container. Present only when products is provided."""

    data: Optional[list[ProductReviewItem]] = UNSET
    total: Optional[int] = UNSET
    """Total number of reviews available for the product across all providers."""

    total_by_provider: Optional[dict[str, Any]] = UNSET
    """Total review count broken down by provider."""


class ReviewsProductReviewDict(TypedDict):
    data: NotRequired[list[ProductReviewItemDict]]
    total: NotRequired[int]
    total_by_provider: NotRequired[dict[str, Any]]
