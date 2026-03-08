# -*- coding: utf-8 -*-
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from models import User, UserAge, Feedback
from typing import List

app = FastAPI()

feedbacks_list: List[dict] = []


@app.get("/", response_class=HTMLResponse)
def read_html():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}


@app.get("/users")
def get_user():
    return User(name="Vova naumenko", id=1)


@app.post("/user")
def check_adult(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }


@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks_list.append(feedback.model_dump())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}