from sqlalchemy import Column, Integer, String, Date, Text
from sqlalchemy.orm import relationship
from config.database import Base


class Director(Base):
    __tablename__ = "directors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)

    birth_date = Column(Date, nullable=True)
    biography = Column(Text, nullable=True)

    movies = relationship("Movie", back_populates="director",
                          cascade="all, delete-orphan")
    def __repr__(self):
        return f"<Director {self.first_name} {self.last_name}>"