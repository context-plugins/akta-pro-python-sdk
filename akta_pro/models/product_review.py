from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reviews_product_review import ReviewsProductReview, ReviewsProductReviewDict


class ProductReview(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for the product. Use this value in the products query parameter to fetch reviews."""

    product_name: Optional[str] = UNSET
    """Display name of the product."""

    main_category: Optional[str] = UNSET
    """Primary category of the product."""

    categories: Optional[list[str]] = UNSET
    """All categories the product belongs to."""

    description: Optional[str] = UNSET
    """Description of the product."""

    rating: Optional[dict[str, Any]] = UNSET
    """Average rating per review provider. Keys are provider identifiers (e.g. g2) and values are floats. Present only
    when products is provided."""

    star_distribution: Optional[dict[str, Any]] = UNSET
    """Distribution of star ratings per review provider. Keys are provider identifiers (e.g. g2), values are objects
    keyed by star value (1 through 5) with integer counts. Present only when products is provided."""

    pros_list: Optional[list[str]] = UNSET
    """Aggregated pros mentioned across reviews. Present only when products is provided."""

    cons_list: Optional[list[str]] = UNSET
    """Aggregated cons mentioned across reviews. Present only when products is provided."""

    pricing: Optional[list[dict[str, Any]]] = UNSET
    """Pricing information for the product. Present only when products is provided."""

    reviews: Optional[ReviewsProductReview] = UNSET
    """Reviews container. Present only when products is provided."""


class ProductReviewDict(TypedDict):
    id: NotRequired[str]
    product_name: NotRequired[str]
    main_category: NotRequired[str]
    categories: NotRequired[list[str]]
    description: NotRequired[str]
    rating: NotRequired[dict[str, Any]]
    star_distribution: NotRequired[dict[str, Any]]
    pros_list: NotRequired[list[str]]
    cons_list: NotRequired[list[str]]
    pricing: NotRequired[list[dict[str, Any]]]
    reviews: NotRequired[ReviewsProductReviewDict]
