import json
import os
from typing import List, Dict, Any
from .base_storage import BaseStorage


class JSONStorage(BaseStorage):
    """Класс для работы с JSON-файлом"""

    def __init__(self, filename: str = "vacancies.json"):
        super().__init__(filename)
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создание файла, если он не существует"""
        if not os.path.exists(self._filename):
            os.makedirs(os.path.dirname(self._filename), exist_ok=True)
            with open(self._filename, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _read_file(self) -> List[Dict[str, Any]]:
        """Чтение данных из файла"""
        try:
            with open(self._filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_file(self, data: List[Dict[str, Any]]) -> None:
        """Запись данных в файл"""
        with open(self._filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _is_duplicate(self, existing_vacancies: List[Dict[str, Any]], new_vacancy: Dict[str, Any]) -> bool:
        """Проверка на дубликат вакансии"""
        for vacancy in existing_vacancies:
            if (vacancy['title'] == new_vacancy['title'] and
                    vacancy['employer'] == new_vacancy['employer'] and
                    vacancy['url'] == new_vacancy['url']):
                return True
        return False

    def add_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """Добавление вакансий в файл"""
        existing_vacancies = self._read_file()

        for vacancy in vacancies:
            if not self._is_duplicate(existing_vacancies, vacancy):
                existing_vacancies.append(vacancy)

        self._write_file(existing_vacancies)

    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Получение вакансий по критериям"""
        vacancies = self._read_file()

        if not criteria:
            return vacancies

        filtered_vacancies = []
        for vacancy in vacancies:
            match = True
            for key, value in criteria.items():
                if key == 'keyword' and value:
                    keyword = value.lower()
                    if (keyword not in vacancy.get('description', '').lower() and
                            keyword not in vacancy.get('requirements', '').lower() and
                            keyword not in vacancy.get('title', '').lower()):
                        match = False
                        break
                elif key == 'min_salary' and value is not None:
                    salary_from = vacancy.get('salary_from', 0)
                    salary_to = vacancy.get('salary_to', 0)
                    avg_salary = (salary_from + salary_to) / 2 if salary_from and salary_to else max(salary_from,
                                                                                                     salary_to)
                    if avg_salary < value:
                        match = False
                        break
                elif key in vacancy and vacancy[key] != value:
                    match = False
                    break

            if match:
                filtered_vacancies.append(vacancy)

        return filtered_vacancies

    def delete_vacancies(self, criteria: Dict[str, Any] = None) -> None:
        """Удаление вакансий по критериям"""
        if not criteria:
            self.clear_all()
            return

        vacancies = self._read_file()
        vacancies_to_keep = []

        for vacancy in vacancies:
            match = False
            for key, value in criteria.items():
                if key in vacancy and vacancy[key] == value:
                    match = True
                    break

            if not match:
                vacancies_to_keep.append(vacancy)

        self._write_file(vacancies_to_keep)

    def clear_all(self) -> None:
        """Очистка всего файла"""
        self._write_file([])
