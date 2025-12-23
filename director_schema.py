from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional


class DirectorBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100, description="Имя режиссера")
    last_name: str = Field(..., min_length=1, max_length=100, description="Фамилия режиссера")
    birth_date: Optional[date] = None
    biography: Optional[str] = Field(None, max_length=1000, description="Биография режиссера")


class DirectorCreate(DirectorBase):
    @validator('first_name')
    def first_name_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Имя режиссера обязательно")
        return v.strip()

    @validator('last_name')
    def last_name_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Фамилия режиссера обязательна")
        return v.strip()


class DirectorUpdate(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    birth_date: Optional[date] = None
    biography: Optional[str] = Field(None, max_length=1000)


class DirectorResponse(DirectorBase):
    id: int

    class Config:
        from_attributes = True