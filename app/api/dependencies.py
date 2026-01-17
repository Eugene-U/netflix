from typing import Optional
from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from services import AuthService
from domain.schemas import MovieFilter


def get_current_user(
    request: Request,
    db: Session = Depends(get_db)
) -> dict:
    """
    Dependency для получения текущего пользователя
    
    Raises:
        HTTPException 401: Если пользователь не аутентифицирован
    """
    token = request.cookies.get("token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не аутентифицирован"
        )
    
    auth_service = AuthService(db)
    user = auth_service.get_current_user(token, db)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный токен"
        )
    
    return user


def get_auth_service(db: Session = Depends(get_db)):
    """Dependency для получения сервиса аутентификации"""
    return AuthService(db)


def get_movie_service(db: Session = Depends(get_db)):
    """Dependency для получения сервиса фильмов"""
    from services import MovieService
    return MovieService(db)


def get_movie_filters(
    q: Optional[str] = None,
    type: Optional[str] = None,
    rating: Optional[str] = None,
    listed_in: Optional[str] = None,
    page: int = 1,
    per_page: int = 20
) -> MovieFilter:
    """
    Dependency для получения фильтров фильмов
    
    Returns:
        Объект MovieFilter с валидированными параметрами
    """
    if page < 1:
        page = 1
    if per_page < 1 or per_page > 100:
        per_page = 20
    
    return MovieFilter(
        q=q,
        type=type,
        rating=rating,
        listed_in=listed_in,
        page=page,
        per_page=per_page
    )