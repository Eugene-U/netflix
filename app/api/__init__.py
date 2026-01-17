"""API слой приложения"""

from api.routers import auth, movies

__all__ = ["auth", "movies"]