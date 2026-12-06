from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TranslateQueryRequest(SdkBaseModel):
    query: str
    """Natural language description of target companies (e.g. 'series a companies in mumbai working in climate
    tech')."""


class TranslateQueryRequestDict(TypedDict):
    query: str
