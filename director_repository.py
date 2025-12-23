from sqlalchemy.orm import Session
from typing import List, Optional
from models.director import Director
from sqlalchemy import or_, func
class DirectorRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_all(self) -> List[Director]:
        return self.db.query(Director).all()

    def find_by_id(self, director_id: int) -> Optional[Director]:
        return self.db.query(Director).filter(Director.id == director_id).first()

    def save(self, director: Director) -> Director:
        self.db.add(director)
        self.db.commit()
        self.db.refresh(director)
        return director

    def delete_by_id(self, director_id: int) -> bool:
        director = self.find_by_id(director_id)
        if director:
            self.db.delete(director)
            self.db.commit()
            return True
        return False

    def update(self, director_id: int, director_data: dict) -> Optional[Director]:
        director = self.find_by_id(director_id)
        if director:
            for key, value in director_data.items():
                setattr(director, key, value)
            self.db.commit()
            self.db.refresh(director)
        return director

    def search_by_name(self, search_term: str) -> List[Director]:
        return self.db.query(Director).filter(
            or_(
                Director.first_name.ilike(f"%{search_term}%"),
                Director.last_name.ilike(f"%{search_term}%")
            )
        ).all()

    def find_by_last_name(self, last_name: str) -> List[Director]:
        return self.db.query(Director).filter(Director.last_name.ilike(f"%{last_name}%")).all()

    def find_directors_with_movies(self) -> List[Director]:
        from models.movie import Movie
        return self.db.query(Director).join(Movie).distinct().all()

    def count_movies_by_director_id(self, director_id: int) -> int:
        from models.movie import Movie
        return self.db.query(Movie).filter(Movie.director_id == director_id).count()