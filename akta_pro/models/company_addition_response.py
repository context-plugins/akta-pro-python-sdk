from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .existing_company import ExistingCompany, ExistingCompanyDict


class CompanyAdditionResponse(SdkBaseModel):
    already_exists: Optional[bool] = UNSET
    """true if the company is already in the database, in which case no addition request is created. false if a new
    addition request was created."""

    company: Optional[ExistingCompany] = UNSET
    """The existing company's details when already_exists is true; otherwise null."""

    request_id: OptionalNullable[str] = UNSET
    """Unique identifier for the addition request, in UUID format. Use this to check request status or match webhook
    notifications. null when the company already exists."""

    status: OptionalNullable[str] = UNSET
    """Current status of the addition request at submission time. Typically pending. null when the company already
    exists."""

    domain: Optional[str] = UNSET
    """The resolved domain for the submitted company."""

    credits_consumed: Optional[float] = UNSET
    """Credits consumed by the request. This endpoint is free and always returns 0.00."""


class CompanyAdditionResponseDict(TypedDict):
    already_exists: NotRequired[bool]
    company: NotRequired[ExistingCompanyDict]
    request_id: NotRequired[str | None]
    status: NotRequired[str | None]
    domain: NotRequired[str]
    credits_consumed: NotRequired[float]
