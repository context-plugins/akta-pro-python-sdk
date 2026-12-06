from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .review_question_answer import ReviewQuestionAnswer, ReviewQuestionAnswerDict


class ProductReviewItem(SdkBaseModel):
    review_id: Optional[int] = UNSET
    """Unique identifier for the review."""

    review_title: Optional[str] = UNSET
    """Title of the review as submitted by the reviewer."""

    review_content: Optional[str] = UNSET
    """Full text of the review."""

    review_question_answers: Optional[list[ReviewQuestionAnswer]] = UNSET
    """Structured question-and-answer pairs from the review."""

    review_rating: Optional[float] = UNSET
    """Rating given by the reviewer."""

    publish_date: Optional[str] = UNSET
    """Publication date of the review in ISO 8601 format."""

    reviewer_company_size: Optional[str] = UNSET
    """Reviewer's company size band."""

    review_link: Optional[str] = UNSET
    """Link to the original review on the provider's site."""

    provider: Optional[str] = UNSET
    """Review provider identifier."""


class ProductReviewItemDict(TypedDict):
    review_id: NotRequired[int]
    review_title: NotRequired[str]
    review_content: NotRequired[str]
    review_question_answers: NotRequired[list[ReviewQuestionAnswerDict]]
    review_rating: NotRequired[float]
    publish_date: NotRequired[str]
    reviewer_company_size: NotRequired[str]
    review_link: NotRequired[str]
    provider: NotRequired[str]
