from sqlalchemy.orm import Session
from models.director import Director
from models.genre import Genre
from models.movie import Movie
from models.user import User
from datetime import date, datetime
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class DataLoader:
    def __init__(self, db: Session):
        self.db = db

    def load_test_data(self):

        if self.db.query(Director).count() > 0:
            print(" Тестовые данные уже загружены")
            return

        print(" Загрузка тестовых данных для кинотеки...")

        action = Genre(
            name="Боевик",
            description="Экшн, приключения, стрельба"
        )

        drama = Genre(
            name="Драма",
            description="Эмоциональные истории, конфликты"
        )

        comedy = Genre(
            name="Комедия",
            description="Юмористические фильмы"
        )

        self.db.add_all([action, drama, comedy])
        self.db.commit()

        nolan = Director(
            first_name="Кристофер",
            last_name="Нолан",
            birth_date=date(1970, 7, 30),
            biography="Британский кинорежиссер и сценарист"
        )

        tarantino = Director(
            first_name="Квентин",
            last_name="Тарантино",
            birth_date=date(1963, 3, 27),
            biography="Американский кинорежиссер, сценарист и продюсер"
        )

        self.db.add_all([nolan, tarantino])
        self.db.commit()

        inception = Movie(
            title="Начало",
            imdb_id="tt1375666",
            release_date=date(2010, 7, 16),
            available_copies=5,
            director_id=nolan.id,
            genre_id=action.id
        )

        pulp_fiction = Movie(
            title="Криминальное чтиво",
            imdb_id="tt0110912",
            release_date=date(1994, 10, 14),
            available_copies=3,
            director_id=tarantino.id,
            genre_id=drama.id
        )

        self.db.add_all([inception, pulp_fiction])
        self.db.commit()

        users_data = [
            {
                "email": "admin@cinema.com",
                "password": "admin123",
                "first_name": "Администратор",
                "last_name": "Кинотеки"
            },
            {
                "email": "user@cinema.com",
                "password": "user123",
                "first_name": "Пользователь",
                "last_name": "Тестовый"
            }
        ]

        for user_data in users_data:
            hashed_password = pwd_context.hash(user_data["password"])
            user = User(
                email=user_data["email"],
                password=hashed_password,
                first_name=user_data["first_name"],
                last_name=user_data["last_name"]
            )
            self.db.add(user)

        self.db.commit()

        print(" Тестовые данные для кинотеки успешно загружены!")
        print(f"   - Режиссеров: {self.db.query(Director).count()}")
        print(f"   - Жанров: {self.db.query(Genre).count()}")
        print(f"   - Фильмов: {self.db.query(Movie).count()}")
        print(f"   - Пользователей: {self.db.query(User).count()}")