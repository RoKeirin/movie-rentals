from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional
from .director_schema import DirectorResponse


class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Название фильма")
    imdb_id: str = Field(..., min_length=9, max_length=20, description="IMDB ID фильма (например, tt0111161)")
    release_date: Optional[date] = None
    available_copies: int = Field(ge=0, description="Доступное количество копий (DVD/Blu-ray)")
    director_id: int = Field(..., gt=0, description="ID режиссера")
    genre_id: Optional[int] = Field(None, gt=0, description="ID жанра")


class MovieCreate(MovieBase):
    @validator('title')
    def title_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Название фильма обязательно")
        return v.strip()

    @validator('imdb_id')
    def imdb_id_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("IMDB ID обязателен")
        return v.strip()


class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    imdb_id: Optional[str] = Field(None, min_length=9, max_length=20)
    release_date: Optional[date] = None
    available_copies: Optional[int] = Field(None, ge=0)
    director_id: Optional[int] = Field(None, gt=0)
    genre_id: Optional[int] = Field(None, gt=0)


class MovieResponse(MovieBase):
    id: int
    director: Optional[DirectorResponse] = None
    genre_name: Optional[str] = None

    class Config:
        from_attributes = True