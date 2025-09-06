from abc import ABC, abstractmethod
import requests
from typing import List, Dict, Any


class BaseAPI(ABC):
    """Абстрактный класс для работы с API сервиса с вакансиями"""

    @abstractmethod
    def __init__(self, base_url: str):
        self._base_url = base_url

    @abstractmethod
    def _connect_to_api(self) -> bool:
        """Подключение к API"""
        pass

    @abstractmethod
    def get_vacancies(self, search_query: str, per_page: int = 100) -> List[Dict[str, Any]]:
        """Получение вакансий по поисковому запросу"""
        pass
    