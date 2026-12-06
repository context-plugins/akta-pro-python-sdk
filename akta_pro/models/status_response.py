from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .status_detail import StatusDetail, StatusDetailDict


class StatusResponse(SdkBaseModel):
    request_id: Optional[str] = UNSET
    """Unique identifier of the request being tracked."""

    request_type: Optional[str] = UNSET
    """The type of request. Example: company_addition"""

    status: Optional[str] = UNSET
    """Current status of the request. Possible values: pending, in_progress, completed, failed."""

    created_at: Optional[str] = UNSET
    """Timestamp when the request was created, in ISO 8601 format."""

    updated_at: Optional[str] = UNSET
    """Timestamp when the request was last updated, in ISO 8601 format."""

    detail: Optional[StatusDetail] = UNSET
    """Request-type-specific details for company_addition request."""


class StatusResponseDict(TypedDict):
    request_id: NotRequired[str]
    request_type: NotRequired[str]
    status: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    detail: NotRequired[StatusDetailDict]
