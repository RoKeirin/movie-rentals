from typing import List, Optional
from sqlalchemy.orm import Session
from models.movie import Movie
from repositories.movie_repository import MovieRepository
from schemas.movie_schema import MovieCreate, MovieUpdate


class MovieService:
    def __init__(self, db: Session):
        self.movie_repository = MovieRepository(db)

    def find_all(self) -> List[Movie]:
        return self.movie_repository.find_all()

    def find_by_id(self, movie_id: int) -> Optional[Movie]:
        return self.movie_repository.find_by_id(movie_id)

    def save(self, movie_create: MovieCreate) -> Movie:
        movie_data = movie_create.model_dump()
        movie = Movie(**movie_data)
        return self.movie_repository.save(movie)

    def delete_by_id(self, movie_id: int) -> bool:
        return self.movie_repository.delete_by_id(movie_id)

    def update(self, movie_id: int, movie_update: MovieUpdate) -> Optional[Movie]:
        update_data = {k: v for k, v in movie_update.model_dump().items() if v is not None}
        return self.movie_repository.update(movie_id, update_data)

    def find_by_title_containing(self, title: str) -> List[Movie]:
        return self.movie_repository.find_by_title_containing(title)

    def find_by_director_id(self, director_id: int) -> List[Movie]:
        return self.movie_repository.find_by_director_id(director_id)

    def find_by_imdb_id(self, imdb_id: str) -> Optional[Movie]:
        return self.movie_repository.find_by_imdb_id(imdb_id)

    def find_available_movies(self) -> List[Movie]:
        return self.movie_repository.find_available_movies()

    def find_by_title_and_director_lastname(self, title: str, director_lastname: str) -> List[Movie]:
        return self.movie_repository.find_by_title_and_director_lastname(title, director_lastname)

    def find_by_genre_id(self, genre_id: int) -> List[Movie]:
        return self.movie_repository.find_by_genre_id(genre_id)