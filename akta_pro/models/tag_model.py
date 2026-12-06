from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    name: Optional[str] = UNSET
    """Human-readable tag label."""

    code: Optional[str] = UNSET
    """Machine-readable tag code."""

    is_primary: Optional[bool] = UNSET
    """True if this is the primary event tag."""


class TagModelDict(TypedDict):
    name: NotRequired[str]
    code: NotRequired[str]
    is_primary: NotRequired[bool]
