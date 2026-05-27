# ⚽ Football Scout SaaS - Backend API

Backend для футбольного скаутинга с расширенными фильтрами и AI-поиском.

## 🚀 Быстрый старт

### Локальный запуск (SQLite)

```bash
# Клонировать репозиторий
git clone https://github.com/EUBOG/football_scout_saas.git
cd football_scout_saas

# Создать виртуальное окружение
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows

# Установить зависимости
pip install -r requirements.txt

# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Запустить сервер
python manage.py runserver
```

### 📡 API Endpoints
| Метод | Эндпоинт | Описание | Пример |
|-------|----------|----------|--------|
| GET | `/api/players/` | Список всех игроков | `curl http://localhost:8000/api/players/` |
| GET | `/api/players/{id}/` | Получить игрока по ID | `curl http://localhost:8000/api/players/1/` |
| POST | `/api/players/` | Создать нового игрока | `curl -X POST ... -d '{"name":"Messi"}'` |
| PUT | `/api/players/{id}/` | Обновить игрока | `curl -X PUT ... -d '{"goals":30}'` |
| DELETE | `/api/players/{id}/` | Удалить игрока | `curl -X DELETE http://localhost:8000/api/players/1/` |
| GET | `/api/teams/` | Список команд | `curl http://localhost:8000/api/teams/` |
| POST | `/api/players/ai_search/` | AI-поиск игроков | `curl -X POST ... -d '{"query":"молодые форварды"}'` |
| GET | `/api/docs/` | Swagger документация | Открыть в браузере |

### 🔍 Параметры фильтрации

| Параметр | Тип | Описание | Пример |
|----------|-----|----------|--------|
| `position` | string | Позиция игрока (FW, MF, DF, GK) | `?position=FW` |
| `min_age` | int | Минимальный возраст | `?min_age=20` |
| `max_age` | int | Максимальный возраст | `?max_age=30` |
| `min_goals` | int | Минимум голов | `?min_goals=10` |
| `min_rating` | float | Минимальный рейтинг | `?min_rating=7.5` |
| `search` | string | Поиск по имени/команде | `?search=Messi` |
| `ordering` | string | Сортировка (поставьте - для убывания) | `?ordering=-goals` |

### 📝 Примеры запросов с фильтрацией
```bash
# Нападающие старше 23 лет с рейтингом выше 8
GET /api/players/?position=FW&min_age=23&min_rating=8

# Топ-10 бомбардиров
GET /api/players/?ordering=-goals

# Поиск игроков Реала
GET /api/players/?search=Real

# Молодые полузащитники с большим количеством ассистов
GET /api/players/?position=MF&max_age=25&ordering=-assists
```

### 🐳 Запуск через Docker
```bash
docker-compose up --build
```

### 📚 Документация API
Swagger UI: http://localhost:8000/api/docs/

Админка: http://localhost:8000/admin/

### 🛠 Технологии
Django 5.0
Django REST Framework
PostgreSQL / SQLite
Docker