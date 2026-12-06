from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Industry(SdkBaseModel):
    name: Optional[str] = UNSET
    """Industry name."""

    code: Optional[str] = UNSET
    """Machine-readable industry code."""

    is_primary: Optional[bool] = UNSET
    """True if this is the primary industry classification."""


class IndustryDict(TypedDict):
    name: NotRequired[str]
    code: NotRequired[str]
    is_primary: NotRequired[bool]
