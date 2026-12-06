from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmployeeReviewItem(SdkBaseModel):
    id: Optional[int] = UNSET
    """Unique identifier for the review."""

    summary: Optional[str] = UNSET
    """Review headline or summary."""

    pros: Optional[str] = UNSET
    """Pros described by the reviewer."""

    cons: Optional[str] = UNSET
    """Cons described by the reviewer."""

    rating: Optional[int] = UNSET
    """Overall star rating given by the reviewer."""

    review_link: Optional[str] = UNSET
    """Link to the original review on the provider's site."""

    job_title: Optional[str] = UNSET
    """Job title of the reviewer."""

    review_date: Optional[str] = UNSET
    """Publication date of the review."""

    employment_status: Optional[str] = UNSET
    """Employment type of the reviewer. Example: REGULAR, CONTRACT."""

    is_current_employee: Optional[bool] = UNSET
    """True if the reviewer was a current employee at the time of writing."""

    years_of_employment: Optional[int] = UNSET
    """Reviewer's tenure at the company in years."""

    location: Optional[str] = UNSET
    """Location of the reviewer."""

    country_code: Optional[str] = UNSET
    """Country code of the reviewer's location."""

    helpful_count: Optional[int] = UNSET
    """Number of users who marked the review as helpful."""

    not_helpful_count: Optional[int] = UNSET
    """Number of users who marked the review as not helpful."""

    career_opportunities_rating: Optional[int] = UNSET
    """Reviewer's rating for career opportunities."""

    ceo_rating: Optional[str] = UNSET
    """Reviewer's CEO sentiment. Example: APPROVE, DISAPPROVE."""

    compensation_and_benefits_rating: Optional[int] = UNSET
    """Reviewer's rating for compensation and benefits."""

    culture_and_values_rating: Optional[int] = UNSET
    """Reviewer's rating for culture and values."""

    diversity_and_inclusion_rating: Optional[int] = UNSET
    """Reviewer's rating for diversity and inclusion."""

    senior_management_rating: Optional[int] = UNSET
    """Reviewer's rating for senior management."""

    work_life_balance_rating: Optional[int] = UNSET
    """Reviewer's rating for work-life balance."""

    language: Optional[str] = UNSET
    """Language code of the review."""

    provider: Optional[str] = UNSET
    """Review provider identifier."""


class EmployeeReviewItemDict(TypedDict):
    id: NotRequired[int]
    summary: NotRequired[str]
    pros: NotRequired[str]
    cons: NotRequired[str]
    rating: NotRequired[int]
    review_link: NotRequired[str]
    job_title: NotRequired[str]
    review_date: NotRequired[str]
    employment_status: NotRequired[str]
    is_current_employee: NotRequired[bool]
    years_of_employment: NotRequired[int]
    location: NotRequired[str]
    country_code: NotRequired[str]
    helpful_count: NotRequired[int]
    not_helpful_count: NotRequired[int]
    career_opportunities_rating: NotRequired[int]
    ceo_rating: NotRequired[str]
    compensation_and_benefits_rating: NotRequired[int]
    culture_and_values_rating: NotRequired[int]
    diversity_and_inclusion_rating: NotRequired[int]
    senior_management_rating: NotRequired[int]
    work_life_balance_rating: NotRequired[int]
    language: NotRequired[str]
    provider: NotRequired[str]
