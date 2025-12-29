"""
Модуль сущности 'Категория'
"""

from src.core.exceptions import ValidationError

class Category:
    """Класс категории операций"""
    
    def __init__(self, name: str, category_type: str, id: int = None):
        self.id = id
        self.name = name
        self.category_type = category_type  # 'income' или 'expense'
        
        self._validate()
    
    def _validate(self):
        """Валидация данных категории"""
        if not self.name.strip():
            raise ValidationError("Название категории не может быть пустым")
        if self.category_type not in ['income', 'expense']:
            raise ValidationError("Тип категории должен быть 'income' или 'expense'")