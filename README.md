# Task Manager API

API для управления проектами, задачами, тегами и комментариями. Разработано на Django REST Framework.

## Стек

- Django 5
- Django REST Framework
- drf-spectacular (Swagger UI)
- MS SQL Server

## Запуск

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Swagger UI: http://127.0.0.1:8000/api/schema/swagger-ui/

Админка: http://127.0.0.1:8000/admin/

## Структура проекта

```
task_manager/
├── manage.py
├── requirements.txt
├── task_manager/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── api_v1/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── permissions.py
    ├── admin.py
    └── migrations/
```

## Эндпоинты

### Проекты

| Метод | URL | Описание |
|---|---|---|
| GET | /api/v1/projects/ | Список проектов |
| GET | /api/v1/projects/{id}/ | Один проект |
| POST | /api/v1/projects/ | Создать один или несколько |
| PUT | /api/v1/projects/{id}/ | Полное обновление |
| PATCH | /api/v1/projects/{id}/ | Частичное обновление |
| DELETE | /api/v1/projects/{id}/ | Удалить один или несколько (?ids=1,2,3) |

Фильтры: ?name=

### Теги

| Метод | URL | Описание |
|---|---|---|
| GET | /api/v1/tags/ | Список тегов |
| GET | /api/v1/tags/{id}/ | Один тег |
| POST | /api/v1/tags/ | Создать один или несколько |
| PUT | /api/v1/tags/{id}/ | Полное обновление |
| PATCH | /api/v1/tags/{id}/ | Частичное обновление |
| DELETE | /api/v1/tags/{id}/ | Удалить один или несколько (?ids=1,2,3) |

Фильтры: ?name=

### Задачи

| Метод | URL | Описание |
|---|---|---|
| GET | /api/v1/tasks/ | Список задач |
| GET | /api/v1/tasks/{id}/ | Одна задача |
| POST | /api/v1/tasks/ | Создать одну или несколько |
| PUT | /api/v1/tasks/{id}/ | Полное обновление |
| PATCH | /api/v1/tasks/{id}/ | Частичное обновление |
| DELETE | /api/v1/tasks/{id}/ | Удалить одну или несколько (?ids=1,2,3) |

Фильтры: ?title=, ?project_id=, ?status=, ?priority=, ?tag_id=

Значения status: new, in_progress, done

Значения priority: low, medium, high

### Комментарии

| Метод | URL | Описание |
|---|---|---|
| GET | /api/v1/comments/ | Список комментариев |
| GET | /api/v1/comments/{id}/ | Один комментарий |
| POST | /api/v1/comments/ | Создать один или несколько |
| PUT | /api/v1/comments/{id}/ | Полное обновление |
| PATCH | /api/v1/comments/{id}/ | Частичное обновление |
| DELETE | /api/v1/comments/{id}/ | Удалить один или несколько (?ids=1,2,3) |

Фильтры: ?task_id=

## Примеры запросов

Создать проект:
```json
{"name": "Веб-сайт", "description": "Разработка корпоративного сайта"}
```

Создать несколько проектов:
```json
[{"name": "Мобильное приложение"}, {"name": "API сервер"}]
```

Создать задачу:
```json
{
    "title": "Разработать главную страницу",
    "description": "Сверстать макет по дизайну",
    "status": "new",
    "priority": "high",
    "deadline": "2025-12-31",
    "project_id": 1,
    "tag_ids": [1, 2]
}
```

Создать комментарий:
```json
{"task_id": 1, "text": "Взял задачу в работу"}
```
