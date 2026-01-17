from sqlalchemy import Column, Integer, String, Date, Text, Index
from sqlalchemy.dialects.postgresql import ARRAY
from core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(128), nullable=False)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username})>"


class Movie(Base):
    __tablename__ = "movies"

    show_id = Column(String(20), primary_key=True)
    type = Column(String(20), index=True, nullable=False)
    title = Column(String(255), index=True, nullable=False)
    director = Column(ARRAY(String(100)))
    cast = Column(ARRAY(String(100)))
    country = Column(ARRAY(String(100)))
    date_added = Column(Date)
    release_year = Column(Integer, index=True)
    rating = Column(String(10), index=True)
    duration = Column(String(50))
    listed_in = Column(ARRAY(String(100)), index=True)
    description = Column(Text)

    def __repr__(self) -> str:
        return f"<Movie(show_id={self.show_id}, title={self.title})>"