#!/usr/bin/env python3
"""
Основной модуль для запуска менеджера вакансий.
"""

import os
import sys

# Добавляем src в путь для импорта
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.api.hh_api import HHAPI
from src.models.vacancy import Vacancy
from src.storage.json_storage import JSONStorage
from src.utils.helpers import (
    filter_vacancies_by_keyword,
    sort_vacancies_by_salary,
    get_top_vacancies,
    print_vacancies,
    convert_to_vacancy_objects,
    convert_from_vacancy_objects
)


class VacancyManager:
    """Менеджер для работы с вакансиями"""

    def __init__(self):
        self.api = HHAPI()
        self.storage = JSONStorage("data/vacancies.json")

    def fetch_and_save_vacancies(self, search_query: str) -> None:
        """Получение и сохранение вакансий"""
        print(f"Поиск вакансий по запросу: '{search_query}'...")

        try:
            # Получаем данные с API
            hh_data = self.api.get_vacancies(search_query)

            # Конвертируем в объекты Vacancy
            vacancies = [Vacancy.from_hh_data(item) for item in hh_data]

            # Конвертируем обратно в словари для сохранения
            vacancies_data = convert_from_vacancy_objects(vacancies)

            # Сохраняем в файл
            self.storage.add_vacancies(vacancies_data)

            print(f"Найдено и сохранено {len(vacancies)} вакансий.")

        except Exception as e:
            print(f"Ошибка при получении вакансий: {e}")

    def get_top_n_vacancies(self, n: int) -> list:
        """Получение топ N вакансий по зарплате"""
        data = self.storage.get_vacancies()
        vacancies = convert_to_vacancy_objects(data)

        # Фильтруем вакансии с указанной зарплатой
        vacancies_with_salary = [v for v in vacancies if v.avg_salary > 0]

        if not vacancies_with_salary:
            print("Нет вакансий с указанной зарплатой.")
            return []

        sorted_vacancies = sort_vacancies_by_salary(vacancies_with_salary)
        return get_top_vacancies(sorted_vacancies, n)

    def get_vacancies_by_keyword(self, keyword: str) -> list:
        """Получение вакансий по ключевому слову"""
        data = self.storage.get_vacancies()
        vacancies = convert_to_vacancy_objects(data)
        return filter_vacancies_by_keyword(vacancies, keyword)

    def show_all_vacancies(self) -> None:
        """Показать все сохраненные вакансии"""
        data = self.storage.get_vacancies()
        vacancies = convert_to_vacancy_objects(data)
        print_vacancies(vacancies)

    def clear_storage(self) -> None:
        """Очистка хранилища"""
        self.storage.clear_all()
        print("Хранилище очищено.")


def main():
    """Основная функция взаимодействия с пользователем"""
    # Создаем папку data если её нет
    os.makedirs("data", exist_ok=True)

    manager = VacancyManager()

    while True:
        print("\n" + "=" * 50)
        print("МЕНЕДЖЕР ВАКАНСИЙ HH.RU")
        print("=" * 50)
        print("1. Поиск и сохранение вакансий")
        print("2. Показать топ N вакансий по зарплате")
        print("3. Поиск вакансий по ключевому слову")
        print("4. Показать все сохраненные вакансии")
        print("5. Очистить хранилище")
        print("6. Выход")
        print("=" * 50)

        choice = input("Выберите действие (1-6): ").strip()

        if choice == "1":
            search_query = input("Введите поисковый запрос: ").strip()
            if search_query:
                manager.fetch_and_save_vacancies(search_query)
            else:
                print("Поисковый запрос не может быть пустым.")

        elif choice == "2":
            try:
                n = int(input("Введите количество вакансий для показа: ").strip())
                if n > 0:
                    top_vacancies = manager.get_top_n_vacancies(n)
                    print(f"\nТоп {n} вакансий по зарплате:")
                    print_vacancies(top_vacancies)
                else:
                    print("Число должно быть положительным.")
            except ValueError:
                print("Пожалуйста, введите корректное число.")

        elif choice == "3":
            keyword = input("Введите ключевое слово для поиска: ").strip()
            if keyword:
                filtered_vacancies = manager.get_vacancies_by_keyword(keyword)
                print(f"\nНайдено {len(filtered_vacancies)} вакансий с ключевым словом '{keyword}':")
                print_vacancies(filtered_vacancies)
            else:
                print("Ключевое слово не может быть пустым.")

        elif choice == "4":
            print("\nВсе сохраненные вакансии:")
            manager.show_all_vacancies()

        elif choice == "5":
            confirm = input("Вы уверены? Все данные будут удалены. (y/n): ").strip().lower()
            if confirm == 'y':
                manager.clear_storage()

        elif choice == "6":
            print("До свидания!")
            break

        else:
            print("Неверный выбор. Пожалуйста, выберите от 1 до 6.")


if __name__ == "__main__":
    main()
