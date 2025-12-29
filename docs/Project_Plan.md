# Project_Plan.md

## Проект: Personal Finance Manager (PFM)

### 7. Основные модули системы

**- core (Ядро)**: Содержит основные сущности приложения (Operation, Category) и бизнес-правила. Отвечает за валидацию данных и определение структуры основных объектов предметной области.

**- data (Работа с данными)**: Обеспечивает взаимодействие с системой хранения (SQLite базой данных). Выполняет операции сохранения, загрузки, обновления и удаления финансовых операций и категорий.

**- services (Сервисный слой)**: Содержит бизнес-логику приложения: расчёт текущего баланса, фильтрацию операций по критериям, формирование финансовой статистики и отчётов.

**- ui (Пользовательский интерфейс)**: Отвечает за отображение информации пользователю и обработку пользовательского ввода. Содержит все окна, диалоги, таблицы и другие элементы графического интерфейса.

**- application (Приложение)**: Собирает все модули в единое целое. Содержит точку входа в программу, конфигурацию приложения и инициализацию основных компонентов.

### 8. Файловая структура проекта
pfm-app/
│
├── .gitignore
├── README.md
├── requirements.txt
├── main.py
├── config.py
│
├── src/
│ ├── init.py
│ │
│ ├── core/
│ │ ├── init.py
│ │ ├── entities/
│ │ │ ├── init.py
│ │ │ ├── operation.py
│ │ │ └── category.py
│ │ └── exceptions.py
│ │
│ ├── data/
│ │ ├── init.py
│ │ ├── database.py
│ │ └── repositories/
│ │ ├── init.py
│ │ ├── operation_repository.py
│ │ └── category_repository.py
│ │
│ ├── services/
│ │ ├── init.py
│ │ ├── balance_service.py
│ │ ├── operation_service.py
│ │ ├── category_service.py
│ │ └── report_service.py
│ │
│ ├── ui/
│ │ ├── init.py
│ │ ├── main_window.py
│ │ ├── components/
│ │ │ ├── init.py
│ │ │ ├── operations_table.py
│ │ │ ├── balance_widget.py
│ │ │ └── category_combobox.py
│ │ └── dialogs/
│ │ ├── init.py
│ │ ├── operation_dialog.py
│ │ └── category_dialog.py
│ │
│ └── application/
│ ├── init.py
│ └── app.py
│
├── tests/
│ ├── init.py
│ ├── test_core/
│ │ ├── init.py
│ │ ├── test_operation.py
│ │ └── test_category.py
│ ├── test_data/
│ │ ├── init.py
│ │ ├── test_operation_repository.py
│ │ └── test_category_repository.py
│ ├── test_services/
│ │ ├── init.py
│ │ ├── test_balance_service.py
│ │ └── test_report_service.py
│ └── test_ui/
│ ├── init.py
│ └── test_main_window.py
│
├── docs/
│ └── Project_Plan.md
│
└── resources/
├── app_config.ini
└── database_schema.sql
