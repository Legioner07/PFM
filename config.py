"""
Конфигурация приложения
"""

import os

# Настройки базы данных
DATABASE_PATH = os.path.join('data', 'finance.db')
DATABASE_SCHEMA = 'resources/database_schema.sql'

# Настройки приложения
APP_NAME = "Personal Finance Manager"
APP_VERSION = "1.0.0"