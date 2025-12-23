from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from config.database import get_db
from services.movie_service import MovieService
from services.director_service import DirectorService
from services.genre_service import GenreService
from schemas.movie_schema import MovieResponse, MovieCreate, MovieUpdate
from config.dependencies import get_current_active_user

router = APIRouter(prefix="/api/movies", tags=["movies"])


@router.get("/", response_model=List[MovieResponse])
def get_all_movies(
    skip: int = Query(0, ge=0, description="Пропустить записей"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит записей"),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)):
    movie_service = MovieService(db)
    movies = movie_service.find_all()
    return movies[skip:skip + limit]


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie_by_id(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    movie_service = MovieService(db)
    movie = movie_service.find_by_id(movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фильм с ID {movie_id} не найден"
        )
    return movie


@router.post("/", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(
    movie_create: MovieCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    movie_service = MovieService(db)
    director_service = DirectorService(db)
    genre_service = GenreService(db)

    director = director_service.find_by_id(movie_create.director_id)
    if not director:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Режиссер с ID {movie_create.director_id} не существует"
        )

    if movie_create.genre_id:
        genre = genre_service.find_by_id(movie_create.genre_id)
        if not genre:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Жанр с ID {movie_create.genre_id} не существует"
            )

    existing_movie = movie_service.find_by_imdb_id(movie_create.imdb_id)
    if existing_movie:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Фильм с IMDB ID {movie_create.imdb_id} уже существует"
        )

    return movie_service.save(movie_create)


@router.put("/{movie_id}", response_model=MovieResponse)
def update_movie(
    movie_id: int,
    movie_update: MovieUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    movie_service = MovieService(db)

    existing_movie = movie_service.find_by_id(movie_id)
    if not existing_movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фильм с ID {movie_id} не найден"
        )

    if movie_update.director_id:
        director_service = DirectorService(db)
        director = director_service.find_by_id(movie_update.director_id)
        if not director:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Режиссер с ID {movie_update.director_id} не существует"
            )

    if movie_update.imdb_id and movie_update.imdb_id != existing_movie.imdb_id:
        movie_with_imdb = movie_service.find_by_imdb_id(movie_update.imdb_id)
        if movie_with_imdb and movie_with_imdb.id != movie_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Фильм с IMDB ID {movie_update.imdb_id} уже существует"
            )

    updated_movie = movie_service.update(movie_id, movie_update)
    if not updated_movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фильм с ID {movie_id} не найден"
        )
    return updated_movie


@router.get("/public/", response_model=List[MovieResponse])
def get_public_movies(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    movies = movie_service.find_all()
    return movies[skip:skip + limit]


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user)
):
    movie_service = MovieService(db)
    if not movie_service.delete_by_id(movie_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фильм с ID {movie_id} не найден"
        )


@router.get("/search/title/{title}", response_model=List[MovieResponse])
def search_movies_by_title(
    title: str,
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    return movie_service.find_by_title_containing(title)


@router.get("/director/{director_id}", response_model=List[MovieResponse])
def get_movies_by_director(
    director_id: int,
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    return movie_service.find_by_director_id(director_id)


@router.get("/imdb/{imdb_id}", response_model=MovieResponse)
def get_movie_by_imdb_id(
    imdb_id: str,
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    movie = movie_service.find_by_imdb_id(imdb_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фильм с IMDB ID {imdb_id} не найден"
        )
    return movie


@router.get("/available/", response_model=List[MovieResponse])
def get_available_movies(
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    return movie_service.find_available_movies()


@router.get("/genre/{genre_id}", response_model=List[MovieResponse])
def get_movies_by_genre(
    genre_id: int,
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    return movie_service.find_by_genre_id(genre_id)


@router.get("/new/", response_model=List[MovieResponse])
def get_new_movies(
    db: Session = Depends(get_db)):
    movie_service = MovieService(db)
    return movie_service.find_new_movies()