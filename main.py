from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field, validator
from typing import List
from models import User, UserWithAge, Feedback

my_app = FastAPI()

# ---------------------------
# Задание 1.2: отдаём HTML
# ---------------------------
@my_app.get("/html", response_class=HTMLResponse)
def get_html():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# ---------------------------
# Задание 1.3: POST /calculate
# ---------------------------
class Numbers(BaseModel):
    num1: float
    num2: float

@my_app.post("/calculate")
def calculate(numbers: Numbers):
    return {"result": numbers.num1 + numbers.num2}

# ---------------------------
# Задание 1.4: GET /users
# ---------------------------
user_instance = User(name="Иван Иванов", id=1)

@my_app.get("/users")
def get_user():
    # Возвращаем словарь, чтобы JSON корректно отображался
    return user_instance.dict()

# ---------------------------
# Задание 1.5: POST /user с is_adult
# ---------------------------
@my_app.post("/user")
def check_adult(user: UserWithAge):
    is_adult = user.age >= 18
    return {**user.dict(), "is_adult": is_adult}

# ---------------------------
# Задание 2.1–2.2: POST /feedback
# ---------------------------
feedbacks: List[dict] = []

@my_app.post("/feedback")
def create_feedback(feedback: Feedback):
    # Проверка на запрещённые слова
    banned_words = ["кринж", "рофл", "вайб"]
    for word in banned_words:
        if word.lower() in feedback.message.lower():
            raise HTTPException(
                status_code=422, 
                detail={"error": "Использование недопустимых слов"}
            )
    # Сохраняем отзыв как словарь
    feedbacks.append(feedback.dict())
    return JSONResponse(
        content={"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."},
        media_type="application/json; charset=utf-8"
    )


    
