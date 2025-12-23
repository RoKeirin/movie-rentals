from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from config.database import Base


class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)

    movies = relationship("Movie", back_populates="genre",
                          cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Genre {self.name}>"