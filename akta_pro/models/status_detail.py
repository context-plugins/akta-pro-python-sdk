from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class StatusDetail(SdkBaseModel):
    """Request-type-specific details for company_addition request."""

    company_addition_request_id: Optional[str] = UNSET
    """Identifier of the underlying request record."""

    company_name: Optional[str] = UNSET
    """Name of the company submitted for addition."""

    domain: Optional[str] = UNSET
    """Resolved domain of the submitted company."""

    status: Optional[str] = UNSET
    """Status of the underlying request. Possible values: pending, in_progress, completed, failed."""

    reason: OptionalNullable[str] = UNSET
    """Explanation when the request did not succeed. null unless the request has failed."""

    company_uuid: OptionalNullable[str] = UNSET
    """Akta UUID of the company once it has been added. null until the request is completed."""

    created_at: Optional[str] = UNSET
    """Timestamp when the underlying request was created, in ISO 8601 format."""

    updated_at: Optional[str] = UNSET
    """Timestamp when the underlying request was last updated, in ISO 8601 format."""


class StatusDetailDict(TypedDict):
    company_addition_request_id: NotRequired[str]
    company_name: NotRequired[str]
    domain: NotRequired[str]
    status: NotRequired[str]
    reason: NotRequired[str | None]
    company_uuid: NotRequired[str | None]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
