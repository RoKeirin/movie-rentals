from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserBase(BaseModel):
    email: EmailStr = Field(..., description="Email для входа в кинотеку")
    first_name: str = Field(..., min_length=1, max_length=50, description="Имя пользователя")
    last_name: str = Field(..., min_length=1, max_length=50, description="Фамилия пользователя")


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="Пароль (мин. 6 символов)")


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = Field(None, description="Новый email")
    password: Optional[str] = Field(None, min_length=6, description="Новый пароль (мин. 6 символов)")
    first_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Новое имя")
    last_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Новая фамилия")


class UserResponse(UserBase):
    id: int
    created_at: datetime = Field(..., description="Дата регистрации в кинотеке")

    class Config:
        from_attributes = True