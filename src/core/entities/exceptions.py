"""
Пользовательские исключения приложения
"""

class ValidationError(Exception):
    """Ошибка валидации данных"""
    pass

class DatabaseError(Exception):
    """Ошибка работы с базой данных"""
    pass

class RepositoryError(Exception):
    """Ошибка репозитория"""
    pass