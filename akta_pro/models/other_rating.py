from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OtherRating(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Rating dimension. Example: business_outlook, ceo, recommend_to_friend, compensation_and_benefits,
    culture_and_values, diversity_and_inclusion, senior_management, work_life_balance."""

    provider: Optional[str] = UNSET
    """Review provider identifier."""

    value: Optional[float] = UNSET
    """Rating value. Sentiment-style dimensions (business_outlook, ceo, recommend_to_friend) are 0 to 1 percentage;
    other dimensions are 0 to 5 scale."""


class OtherRatingDict(TypedDict):
    type_: NotRequired[str]
    provider: NotRequired[str]
    value: NotRequired[float]
