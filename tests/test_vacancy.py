import unittest
import sys
import os

# Добавляем src в путь для импорта
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.models.vacancy import Vacancy


class TestVacancy(unittest.TestCase):

    def setUp(self):
        self.vacancy1 = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary_from=100000,
            salary_to=150000,
            currency="RUR",
            description="Разработка на Python",
            requirements="Опыт работы 2+ года",
            employer="Tech Company"
        )

        self.vacancy2 = Vacancy(
            title="Data Scientist",
            url="https://hh.ru/vacancy/456",
            salary_from=120000,
            salary_to=180000,
            currency="RUR",
            description="Анализ данных",
            requirements="Знание Python, SQL",
            employer="Data Company"
        )

        self.vacancy_no_salary = Vacancy(
            title="Intern",
            url="https://hh.ru/vacancy/789",
            description="Стажировка",
            employer="Startup"
        )

    def test_vacancy_creation(self):
        self.assertEqual(self.vacancy1.title, "Python Developer")
        self.assertEqual(self.vacancy1.salary_from, 100000)
        self.assertEqual(self.vacancy1.avg_salary, 125000)

    def test_salary_validation(self):
        self.assertEqual(self.vacancy_no_salary.salary_from, 0)
        self.assertEqual(self.vacancy_no_salary.avg_salary, 0)

    def test_comparison_methods(self):
        self.assertTrue(self.vacancy2 > self.vacancy1)
        self.assertTrue(self.vacancy1 < self.vacancy2)
        self.assertTrue(self.vacancy1 <= self.vacancy2)

    def test_to_dict_from_dict(self):
        vacancy_dict = self.vacancy1.to_dict()
        new_vacancy = Vacancy.from_dict(vacancy_dict)

        self.assertEqual(self.vacancy1.title, new_vacancy.title)
        self.assertEqual(self.vacancy1.salary_from, new_vacancy.salary_from)

    def test_str_representation(self):
        str_repr = str(self.vacancy1)
        self.assertIn("Python Developer", str_repr)
        self.assertIn("100,000 - 150,000 RUR", str_repr)


if __name__ == "__main__":
    unittest.main()
