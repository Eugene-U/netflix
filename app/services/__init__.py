"""Сервисный слой приложения"""

from services.auth_service import AuthService
from services.movie_service import MovieService
from services.loader_service import DataLoaderService

__all__ = ["AuthService", "MovieService", "DataLoaderService"]