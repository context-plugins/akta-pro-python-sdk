from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CompanyAdditionRequest(SdkBaseModel):
    company_name: str
    """Name of the company to add. Example: solios"""

    website: str
    """Primary website URL of the company. Used to disambiguate and resolve the company. Example:
    https://www.soleosenergy.com/"""


class CompanyAdditionRequestDict(TypedDict):
    company_name: str
    website: str
