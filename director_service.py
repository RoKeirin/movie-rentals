from typing import List, Optional
from sqlalchemy.orm import Session
from models.director import Director
from repositories.director_repository import DirectorRepository
from schemas.director_schema import DirectorCreate, DirectorUpdate


class DirectorService:
    def __init__(self, db: Session):
        self.director_repository = DirectorRepository(db)

    def find_all(self) -> List[Director]:
        return self.director_repository.find_all()

    def find_by_id(self, director_id: int) -> Optional[Director]:
        return self.director_repository.find_by_id(director_id)

    def save(self, director_create: DirectorCreate) -> Director:
        director = Director(**director_create.dict())
        return self.director_repository.save(director)

    def delete_by_id(self, director_id: int) -> bool:
        return self.director_repository.delete_by_id(director_id)

    def update(self, director_id: int, director_update: DirectorUpdate) -> Optional[Director]:
        update_data = {k: v for k, v in director_update.dict().items() if v is not None}
        return self.director_repository.update(director_id, update_data)

    def search_by_name(self, search_term: str) -> List[Director]:
        return self.director_repository.search_by_name(search_term)

    def find_by_last_name(self, last_name: str) -> List[Director]:
        return self.director_repository.find_by_last_name(last_name)

    def find_directors_with_movies(self) -> List[Director]:
        return self.director_repository.find_directors_with_movies()

    def count_movies_by_director_id(self, director_id: int) -> int:
        return self.director_repository.count_movies_by_director_id(director_id)