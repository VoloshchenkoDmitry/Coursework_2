from typing import List, Dict, Any
from src.models.vacancy import Vacancy


def filter_vacancies_by_keyword(vacancies: List[Vacancy], keyword: str) -> List[Vacancy]:
    """Фильтрация вакансий по ключевому слову в описании"""
    if not keyword:
        return vacancies

    keyword = keyword.lower()
    filtered = []

    for vacancy in vacancies:
        if (keyword in vacancy.description.lower() or
                keyword in vacancy.requirements.lower() or
                keyword in vacancy.title.lower()):
            filtered.append(vacancy)

    return filtered


def sort_vacancies_by_salary(vacancies: List[Vacancy]) -> List[Vacancy]:
    """Сортировка вакансий по зарплате (по убыванию)"""
    return sorted(vacancies, key=lambda x: x.avg_salary, reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], top_n: int) -> List[Vacancy]:
    """Получение топ N вакансий"""
    return vacancies[:top_n]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """Вывод вакансий в читаемом формате"""
    if not vacancies:
        print("Вакансии не найдены.")
        return

    for i, vacancy in enumerate(vacancies, 1):
        print(f"\n--- Вакансия #{i} ---")
        print(vacancy)
        print("-" * 50)


def convert_to_vacancy_objects(data: List[Dict[str, Any]]) -> List[Vacancy]:
    """Конвертация данных в объекты Vacancy"""
    vacancies = []
    for item in data:
        try:
            vacancy = Vacancy.from_dict(item)
            vacancies.append(vacancy)
        except Exception as e:
            print(f"Ошибка при создании вакансии: {e}")
    return vacancies


def convert_from_vacancy_objects(vacancies: List[Vacancy]) -> List[Dict[str, Any]]:
    """Конвертация объектов Vacancy в словари"""
    return [vacancy.to_dict() for vacancy in vacancies]
