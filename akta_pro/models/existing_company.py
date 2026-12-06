from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExistingCompany(SdkBaseModel):
    uuid: Optional[str] = UNSET
    """Unique identifier for the company. Pass this as the company parameter in downstream APIs."""

    website: Optional[str] = UNSET
    """Primary website of the company."""

    domain: Optional[str] = UNSET
    """Resolved domain of the company."""

    name: Optional[str] = UNSET
    """Company name."""

    legal_name: Optional[str] = UNSET
    """Legal or registered name of the company."""


class ExistingCompanyDict(TypedDict):
    uuid: NotRequired[str]
    website: NotRequired[str]
    domain: NotRequired[str]
    name: NotRequired[str]
    legal_name: NotRequired[str]
