import pytest
from unittest.mock import Mock, MagicMock
from datetime import date
from sqlalchemy.orm import Session

from services.movie_service import MovieService
from repositories.movie_repository import MovieRepository
from schemas.movie_schema import MovieCreate, MovieUpdate
from models.movie import Movie
from models.director import Director
from models.genre import Genre


class TestMovieService:
    @pytest.fixture
    def mock_db(self):
        return Mock(spec=Session)

    @pytest.fixture
    def movie_service(self, mock_db):
        return MovieService(mock_db)

    @pytest.fixture
    def sample_director(self):
        director = Director(
            first_name="Кристофер",
            last_name="Нолан",
            birth_date=date(1970, 7, 30),
            biography="Британский кинорежиссер"
        )
        director.id = 1
        return director

    @pytest.fixture
    def sample_genre(self):
        genre = Genre(
            name="Боевик",
            description="Экшн, приключения"
        )
        genre.id = 1
        return genre

    @pytest.fixture
    def sample_movie(self, sample_director, sample_genre):
        movie = Movie(
            title="Начало",
            imdb_id="tt1375666",
            release_date=date(2010, 7, 16),
            available_copies=5,
            director_id=1,
            genre_id=1
        )
        movie.id = 1
        movie.director = sample_director
        movie.genre = sample_genre
        return movie

    def test_find_all_should_return_all_movies(self, movie_service, mock_db, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_all = Mock(return_value=expected_movies)
        actual_movies = movie_service.find_all()
        assert len(actual_movies) == 1
        assert actual_movies[0].title == "Начало"
        movie_service.movie_repository.find_all.assert_called_once()

    def test_find_by_id_when_movie_exists_should_return_movie(self, movie_service, sample_movie):
        movie_service.movie_repository.find_by_id = Mock(return_value=sample_movie)
        result = movie_service.find_by_id(1)
        assert result is not None
        assert result.title == "Начало"
        movie_service.movie_repository.find_by_id.assert_called_once_with(1)

    def test_find_by_id_when_movie_not_exists_should_return_none(self, movie_service):
        movie_service.movie_repository.find_by_id = Mock(return_value=None)
        result = movie_service.find_by_id(999)
        assert result is None
        movie_service.movie_repository.find_by_id.assert_called_once_with(999)

    def test_save_should_return_saved_movie(self, movie_service, sample_movie):
        movie_create = MovieCreate(
            title="Начало",
            imdb_id="tt1375666",
            release_date=date(2010, 7, 16),
            available_copies=5,
            director_id=1,
            genre_id=1
        )

        movie_service.movie_repository.save = Mock(return_value=sample_movie)
        result = movie_service.save(movie_create)
        assert result.title == "Начало"
        movie_service.movie_repository.save.assert_called_once()

    def test_delete_by_id_should_call_repository(self, movie_service):
        movie_service.movie_repository.delete_by_id = Mock(return_value=True)
        result = movie_service.delete_by_id(1)
        assert result is True
        movie_service.movie_repository.delete_by_id.assert_called_once_with(1)

    def test_find_by_title_containing_should_return_matching_movies(self, movie_service, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_by_title_containing = Mock(return_value=expected_movies)
        result = movie_service.find_by_title_containing("начало")
        assert len(result) == 1
        assert result[0].title == "Начало"
        movie_service.movie_repository.find_by_title_containing.assert_called_once_with("начало")

    def test_find_by_director_id_should_return_movies_by_director(self, movie_service, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_by_director_id = Mock(return_value=expected_movies)
        result = movie_service.find_by_director_id(1)
        assert len(result) == 1
        assert result[0].title == "Начало"
        movie_service.movie_repository.find_by_director_id.assert_called_once_with(1)

    def test_update_should_return_updated_movie(self, movie_service, sample_movie):
        movie_update = MovieUpdate(title="Начало (Inception)")
        updated_movie = sample_movie
        updated_movie.title = "Начало (Inception)"
        movie_service.movie_repository.update = Mock(return_value=updated_movie)
        result = movie_service.update(1, movie_update)
        assert result.title == "Начало (Inception)"
        movie_service.movie_repository.update.assert_called_once()

    def test_find_by_imdb_id_should_return_movie(self, movie_service, sample_movie):
        movie_service.movie_repository.find_by_imdb_id = Mock(return_value=sample_movie)
        result = movie_service.find_by_imdb_id("tt1375666")
        assert result is not None
        assert result.title == "Начало"
        movie_service.movie_repository.find_by_imdb_id.assert_called_once_with("tt1375666")

    def test_find_by_genre_id_should_return_movies(self, movie_service, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_by_genre_id = Mock(return_value=expected_movies)
        result = movie_service.find_by_genre_id(1)
        assert len(result) == 1
        assert result[0].title == "Начало"
        movie_service.movie_repository.find_by_genre_id.assert_called_once_with(1)

    def test_find_available_movies_should_return_movies_with_copies(self, movie_service, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_available_movies = Mock(return_value=expected_movies)
        result = movie_service.find_available_movies()
        assert len(result) == 1
        assert result[0].title == "Начало"
        movie_service.movie_repository.find_available_movies.assert_called_once()

    def test_find_by_title_and_director_lastname(self, movie_service, sample_movie):
        expected_movies = [sample_movie]
        movie_service.movie_repository.find_by_title_and_director_lastname = Mock(return_value=expected_movies)
        result = movie_service.find_by_title_and_director_lastname("Начало", "Нолан")
        assert len(result) == 1
        assert result[0].title == "Начало"
        movie_service.movie_repository.find_by_title_and_director_lastname.assert_called_once_with("Начало", "Нолан")