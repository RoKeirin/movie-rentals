from sqlalchemy.orm import Session
from typing import List, Optional
from models.movie import Movie
from sqlalchemy import or_, and_


class MovieRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_all(self) -> List[Movie]:
        return self.db.query(Movie).all()

    def find_by_id(self, movie_id: int) -> Optional[Movie]:
        return self.db.query(Movie).filter(Movie.id == movie_id).first()

    def save(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def delete_by_id(self, movie_id: int) -> bool:
        movie = self.find_by_id(movie_id)
        if movie:
            self.db.delete(movie)
            self.db.commit()
            return True
        return False

    def update(self, movie_id: int, movie_data: dict) -> Optional[Movie]:
        movie = self.find_by_id(movie_id)
        if movie:
            for key, value in movie_data.items():
                setattr(movie, key, value)
            self.db.commit()
            self.db.refresh(movie)
        return movie

    def find_by_title_containing(self, title: str) -> List[Movie]:
        return self.db.query(Movie).filter(Movie.title.ilike(f"%{title}%")).all()

    def find_by_imdb_id(self, imdb_id: str) -> Optional[Movie]:
        return self.db.query(Movie).filter(Movie.imdb_id == imdb_id).first()

    def find_by_director_id(self, director_id: int) -> List[Movie]:
        return self.db.query(Movie).filter(Movie.director_id == director_id).all()

    def find_by_genre_id(self, genre_id: int) -> List[Movie]:
        return self.db.query(Movie).filter(Movie.genre_id == genre_id).all()

    def find_available_movies(self, min_copies: int = 1) -> List[Movie]:
        return self.db.query(Movie).filter(Movie.available_copies >= min_copies).all()

    def find_by_title_and_director_lastname(self, title: str, director_lastname: str) -> List[Movie]:
        from models.director import Director
        return self.db.query(Movie).join(Director).filter(
            Movie.title.ilike(f"%{title}%"),
            Director.last_name.ilike(f"%{director_lastname}%")
        ).all()

    def find_new_movies(self, days: int = 30) -> List[Movie]:
        from sqlalchemy import func
        from datetime import datetime, timedelta
        date_threshold = datetime.utcnow() - timedelta(days=days)
        return self.db.query(Movie).filter(Movie.created_at >= date_threshold).all()