from pydantic import BaseModel, Field, validator

# Задания 1.4
class User(BaseModel):
    name: str
    id: int

# Задание 1.5
class UserWithAge(BaseModel):
    name: str
    age: int

# Задания 2.1–2.2
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @validator("message")
    def check_banned_words(cls, v):
        banned_words = ["кринж", "рофл", "вайб"]
        for word in banned_words:
            if word.lower() in v.lower():
                raise ValueError("Использование недопустимых слов")
        return v
