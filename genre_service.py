from typing import List, Optional
from sqlalchemy.orm import Session
from models.genre import Genre
from repositories.genre_repository import GenreRepository


class GenreService:
    def __init__(self, db: Session):
        self.genre_repository = GenreRepository(db)

    def find_all(self) -> List[Genre]:
        return self.genre_repository.find_all()

    def find_by_id(self, genre_id: int) -> Optional[Genre]:
        return self.genre_repository.find_by_id(genre_id)

    def find_by_name(self, name: str) -> Optional[Genre]:
        return self.genre_repository.find_by_name(name)