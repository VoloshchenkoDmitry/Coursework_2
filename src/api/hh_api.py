import requests
from typing import List, Dict, Any
from .base_api import BaseAPI


class HHAPI(BaseAPI):
    """Класс для работы с API hh.ru"""

    def __init__(self):
        super().__init__("https://api.hh.ru")
        self._connected = False

    def _connect_to_api(self) -> bool:
        """Подключение к API hh.ru"""
        try:
            response = requests.get(f"{self._base_url}/vacancies", params={"text": "test", "per_page": 1})
            if response.status_code == 200:
                self._connected = True
                return True
            else:
                self._connected = False
                return False
        except requests.RequestException:
            self._connected = False
            return False

    def get_vacancies(self, search_query: str, per_page: int = 100) -> List[Dict[str, Any]]:
        """Получение вакансий с hh.ru по поисковому запросу"""
        if not self._connected and not self._connect_to_api():
            raise ConnectionError("Не удалось подключиться к API hh.ru")

        params = {
            "text": search_query,
            "per_page": per_page,
            "area": 113,  # Россия
            "only_with_salary": True
        }

        try:
            response = requests.get(f"{self._base_url}/vacancies", params=params)
            response.raise_for_status()

            data = response.json()
            vacancies = data.get("items", [])

            return vacancies
        except requests.RequestException as e:
            raise ConnectionError(f"Ошибка при получении данных: {e}")
