from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseParser(ABC):
    """
    Abstract interface for all input parsers.
    """

    @abstractmethod
    def parse(self, file_path: str) -> Dict[str, Any]:
        """
        Parse an input source and return a standardized candidate dictionary.
        """
        raise NotImplementedError