"""Репозитории для работы с данными"""

from domain.repositories.user_repository import UserRepository
from domain.repositories.movie_repository import MovieRepository

__all__ = ["UserRepository", "MovieRepository"]