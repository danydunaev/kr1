
## Технологии разработки серверных приложений

---

## О проекте
REST API на базе **FastAPI** 

**Стек:** Python, FastAPI, Uvicorn, Pydantic

---

## Установка и запуск

```bash
# Клонировать репозиторий
git clone https://github.com/danydunaev/kr1.git
cd kr1

# Установить зависимости
pip install fastapi uvicorn

# Запустить сервер
uvicorn app:app --reload
 .venv/bin/python3 -m uvicorn main:my_app --reload