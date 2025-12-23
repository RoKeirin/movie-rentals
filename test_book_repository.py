import pytest
from datetime import date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models.movie import Movie
from models.director import Director
from models.genre import Genre
from repositories.movie_repository import MovieRepository
from config.database import Base


class TestMovieRepository:
    @pytest.fixture(scope="function")
    def db_session(self):
        engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
        TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        Base.metadata.create_all(bind=engine)

        session = TestingSessionLocal()
        yield session
        session.close()
        Base.metadata.drop_all(bind=engine)

    @pytest.fixture
    def movie_repository(self, db_session):
        return MovieRepository(db_session)

    @pytest.fixture
    def sample_data(self, db_session):
        director = Director(first_name="Кристофер", last_name="Нолан")
        genre = Genre(name="Боевик", description="Экшн-фильмы")

        db_session.add(director)
        db_session.add(genre)
        db_session.commit()
        db_session.refresh(director)
        db_session.refresh(genre)

        movie = Movie(
            title="Начало",
            imdb_id="tt1375666",
            release_date=date(2010, 7, 16),
            available_copies=5,
            director_id=director.id,
            genre_id=genre.id
        )

        db_session.add(movie)
        db_session.commit()
        db_session.refresh(movie)

        return {
            "director": director,
            "genre": genre,
            "movie": movie
        }

    def test_find_all_should_return_all_movies(self, movie_repository, sample_data):
        movies = movie_repository.find_all()
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_by_id_should_return_movie(self, movie_repository, sample_data):
        movie = movie_repository.find_by_id(sample_data["movie"].id)
        assert movie is not None
        assert movie.title == "Начало"

    def test_find_by_title_containing_should_return_matching_movies(self, movie_repository, sample_data):
        movies = movie_repository.find_by_title_containing("Начало")
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_by_title_containing_partial_match(self, movie_repository, sample_data):
        movies = movie_repository.find_by_title_containing("нача")
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_by_title_containing_no_matches(self, movie_repository, sample_data):
        movies = movie_repository.find_by_title_containing("Несуществующий фильм")
        assert len(movies) == 0

    def test_find_by_imdb_id_should_return_movie(self, movie_repository, sample_data):
        movie = movie_repository.find_by_imdb_id("tt1375666")
        assert movie is not None
        assert movie.title == "Начало"

    def test_find_by_director_id_should_return_movies(self, movie_repository, sample_data):
        movies = movie_repository.find_by_director_id(sample_data["director"].id)
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_by_genre_id_should_return_movies(self, movie_repository, sample_data):
        movies = movie_repository.find_by_genre_id(sample_data["genre"].id)
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_available_movies_should_return_movies_with_copies(self, movie_repository, sample_data):
        movies = movie_repository.find_available_movies()
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_find_by_title_and_director_lastname(self, movie_repository, sample_data):
        movies = movie_repository.find_by_title_and_director_lastname("Начало", "Нолан")
        assert len(movies) == 1
        assert movies[0].title == "Начало"

    def test_save_movie(self, movie_repository, db_session):
        director = Director(first_name="Джеймс", last_name="Кэмерон")
        genre = Genre(name="Фантастика")
        db_session.add(director)
        db_session.add(genre)
        db_session.commit()

        new_movie = Movie(
            title="Аватар",
            imdb_id="tt0499549",
            release_date=date(2009, 12, 18),
            available_copies=3,
            director_id=director.id,
            genre_id=genre.id
        )

        saved_movie = movie_repository.save(new_movie)
        assert saved_movie.id is not None
        assert saved_movie.title == "Аватар"

    def test_update_movie(self, movie_repository, sample_data):
        update_data = {"available_copies": 10}
        updated_movie = movie_repository.update(sample_data["movie"].id, update_data)

        assert updated_movie is not None
        assert updated_movie.available_copies == 10
        assert updated_movie.title == "Начало"

    def test_delete_movie_by_id(self, movie_repository, sample_data):
        result = movie_repository.delete_by_id(sample_data["movie"].id)
        assert result is True

        movies = movie_repository.find_all()
        assert len(movies) == 0