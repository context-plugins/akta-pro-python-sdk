from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .other_rating import OtherRating, OtherRatingDict
from .reviews import Reviews, ReviewsDict


class EmployeeReviews(SdkBaseModel):
    overall_rating: Optional[dict[str, Any]] = UNSET
    """Overall company rating per review provider. Keys are provider identifiers (e.g. glassdoor), values are floats."""

    other_ratings: Optional[list[OtherRating]] = UNSET
    """Dimension-level ratings broken out per provider."""

    reviews: Optional[Reviews] = UNSET


class EmployeeReviewsDict(TypedDict):
    overall_rating: NotRequired[dict[str, Any]]
    other_ratings: NotRequired[list[OtherRatingDict]]
    reviews: NotRequired[ReviewsDict]
