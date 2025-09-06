from __future__ import annotations
from typing import Optional, Dict, Any


class Vacancy:
    """Класс для представления вакансии"""

    __slots__ = ('_title', '_url', '_salary_from', '_salary_to', '_currency',
                 '_description', '_requirements', '_employer')

    def __init__(self, title: str, url: str, salary_from: Optional[int] = None,
                 salary_to: Optional[int] = None, currency: Optional[str] = None,
                 description: Optional[str] = None, requirements: Optional[str] = None,
                 employer: Optional[str] = None):
        self._title = self._validate_title(title)
        self._url = self._validate_url(url)
        self._salary_from = self._validate_salary(salary_from)
        self._salary_to = self._validate_salary(salary_to)
        self._currency = currency if currency else "RUR"
        self._description = description if description else "Описание не указано"
        self._requirements = requirements if requirements else "Требования не указаны"
        self._employer = employer if employer else "Работодатель не указан"

    def _validate_title(self, title: str) -> str:
        """Валидация названия вакансии"""
        if not title or not isinstance(title, str):
            return "Название не указано"
        return title

    def _validate_url(self, url: str) -> str:
        """Валидация URL"""
        if not url or not isinstance(url, str) or not url.startswith('http'):
            return "URL не указан или невалиден"
        return url

    def _validate_salary(self, salary: Optional[int]) -> int:
        """Валидация зарплаты"""
        if salary is None or not isinstance(salary, (int, float)) or salary < 0:
            return 0
        return int(salary)

    @property
    def title(self) -> str:
        return self._title

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary_from(self) -> int:
        return self._salary_from

    @property
    def salary_to(self) -> int:
        return self._salary_to

    @property
    def currency(self) -> str:
        return self._currency

    @property
    def description(self) -> str:
        return self._description

    @property
    def requirements(self) -> str:
        return self._requirements

    @property
    def employer(self) -> str:
        return self._employer

    @property
    def avg_salary(self) -> float:
        """Средняя зарплата"""
        if self._salary_from and self._salary_to:
            return (self._salary_from + self._salary_to) / 2
        elif self._salary_from:
            return float(self._salary_from)
        elif self._salary_to:
            return float(self._salary_to)
        else:
            return 0.0

    def __str__(self) -> str:
        salary_info = f"Зарплата: {self._format_salary()}"
        return (f"Вакансия: {self._title}\n"
                f"Компания: {self._employer}\n"
                f"{salary_info}\n"
                f"Ссылка: {self._url}\n")

    def _format_salary(self) -> str:
        """Форматирование информации о зарплате"""
        if self._salary_from and self._salary_to:
            return f"{self._salary_from:,} - {self._salary_to:,} {self._currency}"
        elif self._salary_from:
            return f"от {self._salary_from:,} {self._currency}"
        elif self._salary_to:
            return f"до {self._salary_to:,} {self._currency}"
        else:
            return "Зарплата не указана"

    # Методы сравнения
    def __eq__(self, other: Vacancy) -> bool:
        if not isinstance(other, Vacancy):
            return False
        return self.avg_salary == other.avg_salary

    def __lt__(self, other: Vacancy) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary < other.avg_salary

    def __le__(self, other: Vacancy) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary <= other.avg_salary

    def __gt__(self, other: Vacancy) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary > other.avg_salary

    def __ge__(self, other: Vacancy) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary >= other.avg_salary

    def to_dict(self) -> Dict[str, Any]:
        """Преобразование в словарь для сохранения"""
        return {
            'title': self._title,
            'url': self._url,
            'salary_from': self._salary_from,
            'salary_to': self._salary_to,
            'currency': self._currency,
            'description': self._description,
            'requirements': self._requirements,
            'employer': self._employer
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> Vacancy:
        """Создание объекта из словаря"""
        return cls(
            title=data.get('title', ''),
            url=data.get('url', ''),
            salary_from=data.get('salary_from'),
            salary_to=data.get('salary_to'),
            currency=data.get('currency'),
            description=data.get('description'),
            requirements=data.get('requirements'),
            employer=data.get('employer')
        )

    @classmethod
    def from_hh_data(cls, hh_data: Dict[str, Any]) -> Vacancy:
        """Создание объекта из данных hh.ru"""
        salary = hh_data.get('salary')
        salary_from = salary.get('from') if salary else None
        salary_to = salary.get('to') if salary else None
        currency = salary.get('currency') if salary else None

        snippet = hh_data.get('snippet', {})
        description = snippet.get('requirement', '') or snippet.get('responsibility', '')

        return cls(
            title=hh_data.get('name', ''),
            url=hh_data.get('alternate_url', ''),
            salary_from=salary_from,
            salary_to=salary_to,
            currency=currency,
            description=description,
            requirements=snippet.get('requirement', ''),
            employer=hh_data.get('employer', {}).get('name', '')
        )
