from typing import Protocol

from src.model.grep.find_text_criteria import FindCriteria
from src.model.grep.find_text_result import FindResult


class Sheet(Protocol):

    def find(self, criteria: FindCriteria) -> list[FindResult]: ...