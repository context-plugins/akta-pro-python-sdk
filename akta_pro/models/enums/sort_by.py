from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortBy(str, Enum):
    """Field to sort results by. Default: relevance"""

    RELEVANCE = "relevance"
    REVENUE_ESTIMATE = "revenue_estimate"
    VALUATION_ESTIMATE = "valuation_estimate"
    EMPLOYEE_RANGE = "employee_range"
    TOTAL_FUNDING = "total_funding"
    FOUNDED_YEAR = "founded_year"

    __str__ = str.__str__


SortByOrStr: TypeAlias = Annotated[SortBy | str, open_enum_validator(SortBy)]
