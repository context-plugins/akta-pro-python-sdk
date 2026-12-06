from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Data(SdkBaseModel):
    uuid: Optional[str] = UNSET
    linkedin_username: Optional[str] = UNSET
    linkedin_official_name: Optional[str] = UNSET
    total_employees: Optional[int] = UNSET
    date: Optional[str] = UNSET
    growth_periods: Optional[list[str]] = UNSET
    headcount_growth: Optional[list[dict[str, Any]]] = UNSET
    headcount_by_function: Optional[list[dict[str, Any]]] = UNSET


class DataDict(TypedDict):
    uuid: NotRequired[str]
    linkedin_username: NotRequired[str]
    linkedin_official_name: NotRequired[str]
    total_employees: NotRequired[int]
    date: NotRequired[str]
    growth_periods: NotRequired[list[str]]
    headcount_growth: NotRequired[list[dict[str, Any]]]
    headcount_by_function: NotRequired[list[dict[str, Any]]]
