from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseStorage(ABC):
    """Абстрактный класс для работы с хранилищем данных"""

    @abstractmethod
    def __init__(self, filename: str):
        self._filename = filename

    @abstractmethod
    def add_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """Добавление вакансий в хранилище"""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Получение вакансий по критериям"""
        pass

    @abstractmethod
    def delete_vacancies(self, criteria: Dict[str, Any] = None) -> None:
        """Удаление вакансий по критериям"""
        pass

    @abstractmethod
    def clear_all(self) -> None:
        """Очистка всего хранилища"""
        pass
