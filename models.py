# -*- coding: utf-8 -*-
from pydantic import BaseModel, field_validator


class User(BaseModel):
    name: str
    id: int


class UserAge(BaseModel):
    name: str
    age: int


class Feedback(BaseModel):
    name: str
    message: str

    @field_validator('name')
    @classmethod
    def name_length(cls, v: str) -> str:
        if len(v) < 2 or len(v) > 50:
            raise ValueError('Имя должно быть от 2 до 50 символов')
        return v

    @field_validator('message')
    @classmethod
    def check_forbidden_words(cls, v: str) -> str:
        forbidden = ['кринж', 'рофл', 'вайб']
        message_lower = v.lower()
        for word in forbidden:
            if word in message_lower:
                raise ValueError('Использование недопустимых слов')
        if len(v) < 10 or len(v) > 500:
            raise ValueError('Сообщение должно быть от 10 до 500 символов')
        return v