"""
Модуль сущности 'Операция'
"""

from datetime import datetime
from src.core.exceptions import ValidationError

class Operation:
    """Класс финансовой операции"""
    
    def __init__(self, amount: float, operation_type: str, category: str, 
                 description: str = "", date: datetime = None, id: int = None):
        self.id = id
        self.amount = amount
        self.operation_type = operation_type  # 'income' или 'expense'
        self.category = category
        self.description = description
        self.date = date or datetime.now()
        
        self._validate()
    
    def _validate(self):
        """Валидация данных операции"""
        if self.amount <= 0:
            raise ValidationError("Сумма операции должна быть положительной")
        if self.operation_type not in ['income', 'expense']:
            raise ValidationError("Тип операции должен быть 'income' или 'expense'")
        if not self.category.strip():
            raise ValidationError("Категория не может быть пустой")