from abc import ABC
from typing import Protocol

from src.model.excel.sheet import Sheet
from src.model.grep.find_text_criteria import FindCriteria
from src.model.grep.find_text_result import FindResult


class Book(Protocol):

    @property
    def sheets(self) -> list[Sheet]: ...
    """ シートの一覧を返却する """

    def find_text(self, criteria: FindCriteria) -> list[FindResult]: ...
