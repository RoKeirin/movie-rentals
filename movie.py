from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    imdb_id = Column(String(20), nullable=True, unique=True)
    release_date = Column(Date, nullable=True)
    available_copies = Column(Integer, default=1)
    director_id = Column(Integer, ForeignKey("directors.id"))
    director = relationship("Director", back_populates="movies")
    genre_id = Column(Integer, ForeignKey("genres.id"), nullable=True)
    genre = relationship("Genre", back_populates="movies")

    def __repr__(self):
        return f"<Movie {self.title}>"

    @property
    def genre_name(self) -> str:
        return self.genre.name if self.genre else None