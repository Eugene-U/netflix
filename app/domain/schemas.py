from datetime import date
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


# Базовые схемы для Movie
class MovieBase(BaseModel):
    show_id: str
    type: str
    title: str
    director: Optional[List[str]] = None
    cast: Optional[List[str]] = None
    country: Optional[List[str]] = None
    date_added: Optional[date] = None
    release_year: int
    rating: str
    duration: Optional[str] = None
    listed_in: Optional[List[str]] = None
    description: Optional[str] = None


class MovieCreate(MovieBase):
    """Схема для создания фильма"""
    pass


class MovieUpdate(BaseModel):
    """Схема для обновления фильма"""
    type: Optional[str] = None
    title: Optional[str] = None
    director: Optional[List[str]] = None
    cast: Optional[List[str]] = None
    country: Optional[List[str]] = None
    date_added: Optional[date] = None
    release_year: Optional[int] = None
    rating: Optional[str] = None
    duration: Optional[str] = None
    listed_in: Optional[List[str]] = None
    description: Optional[str] = None


class MovieResponse(MovieBase):
    """Схема для ответа с фильмом"""
    model_config = ConfigDict(from_attributes=True)


# Схемы для User
class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class UserLogin(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)


# Схемы для фильтрации
class MovieFilter(BaseModel):
    """Схема для фильтрации фильмов"""
    q: Optional[str] = None
    type: Optional[str] = None
    rating: Optional[str] = None
    listed_in: Optional[str] = None
    page: int = 1
    per_page: int = 20
    
    def to_dict(self) -> dict:
        """Преобразует фильтры в словарь для запроса"""
        return {k: v for k, v in self.dict().items() if v is not None}


# Схема для ответа с пагинацией
class PaginatedResponse(BaseModel):
    """Схема для ответа с пагинацией"""
    items: List[MovieResponse]
    total: int
    page: int
    per_page: int
    total_pages: int


# Схема для токена
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"