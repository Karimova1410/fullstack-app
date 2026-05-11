# Full-Stack Task Manager

**Студент:** Каримова Роза  
**Группа:** COMSE-23  
**Курс:** DevOps Essentials

## Архитектура

```
Frontend (HTML/JS + Nginx) → Backend (Flask API) → PostgreSQL
```

## Стек технологий

- **Frontend:** HTML, CSS, JavaScript (статика через Nginx)
- **Backend:** Python Flask REST API
- **Database:** PostgreSQL
- **CI:** GitHub Actions (автотесты pytest)
- **CD:** Railway.app (автодеплой при git push)

## API Endpoints

| Метод | URL | Описание |
|-------|-----|----------|
| GET | /api/data | Получить все задачи |
| POST | /api/data | Добавить задачу |
| DELETE | /api/data/:id | Удалить задачу |
| GET | /api/health | Проверка работы API |

## Локальный запуск

```bash
# Backend
cd backend
pip install -r requirements.txt
DATABASE_URL=postgresql://... python app.py

# Тесты
cd backend
pytest test_app.py -v
```

## Деплой

Проект автоматически деплоится на Railway при каждом `git push` в ветку `main`.
"# fullstack-app" 
