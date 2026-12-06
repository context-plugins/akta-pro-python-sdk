from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompanyStatus(str, Enum):
    """Public market status."""

    PUBLIC = "public"
    PRIVATE = "private"
    ACQUIRED = "acquired"
    DELISTED = "delisted"
    UNKNOWN = "unknown"

    __str__ = str.__str__


CompanyStatusOrStr: TypeAlias = Annotated[CompanyStatus | str, open_enum_validator(CompanyStatus)]
