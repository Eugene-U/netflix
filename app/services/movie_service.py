from typing import Dict, List, Any, Optional
from sqlalchemy.orm import Session

from domain.repositories import MovieRepository
from domain.schemas import MovieFilter, PaginatedResponse, MovieResponse


class MovieService:
    """Сервис для работы с фильмами"""
    
    def __init__(self, db: Session):
        self.movie_repo = MovieRepository(db)
    
    def get_movies_with_filters(self, filters: MovieFilter) -> PaginatedResponse:
        """
        Получить фильмы с фильтрацией и пагинацией
        
        Returns:
            Ответ с пагинацией
        """
        result = self.movie_repo.get_with_filters(filters)
        
        items = [MovieResponse.model_validate(movie) for movie in result["items"]]
        
        return PaginatedResponse(
            items=items,
            total=result["total"],
            page=result["page"],
            per_page=result["per_page"],
            total_pages=result["total_pages"]
        )
    
    def get_filter_options(self) -> Dict[str, List[str]]:
        """
        Получить доступные опции для фильтров
        
        Returns:
            Словарь с опциями фильтров
        """
        return self.movie_repo.get_filter_options()
    
    def get_movie_by_id(self, show_id: str) -> Optional[MovieResponse]:
        """
        Получить фильм по ID
        
        Returns:
            Фильм или None
        """
        movie = self.movie_repo.get_by_id(show_id)
        if movie:
            return MovieResponse.model_validate(movie)
        return None
    
    def get_total_count(self) -> int:
        """
        Получить общее количество фильмов
        
        Returns:
            Количество фильмов
        """
        return self.movie_repo.count()