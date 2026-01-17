from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import distinct, func, or_
from domain.models import Movie
from domain.schemas import MovieFilter


class MovieRepository:
    """Репозиторий для работы с фильмами"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, show_id: str) -> Optional[Movie]:
        """Получить фильм по ID"""
        return self.db.query(Movie).filter(Movie.show_id == show_id).first()
    
    def create(self, movie_data: dict) -> Movie:
        """Создать новый фильм"""
        movie = Movie(**movie_data)
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie
    
    def create_many(self, movies_data: List[dict]) -> None:
        """Создать несколько фильмов"""
        movies = [Movie(**data) for data in movies_data]
        self.db.bulk_save_objects(movies)
        self.db.commit()
    
    def get_with_filters(self, filters: MovieFilter) -> Dict[str, Any]:
        """Получить фильмы с фильтрацией и пагинацией"""
        query = self.db.query(Movie)
        
        if filters.q:
            search_term = f"%{filters.q.lower()}%"
            query = query.filter(func.lower(Movie.title).like(search_term))
        
        if filters.type:
            query = query.filter(Movie.type == filters.type)
        
        if filters.rating:
            query = query.filter(Movie.rating == filters.rating)
        
        if filters.listed_in:
            query = query.filter(Movie.listed_in.contains([filters.listed_in]))
        
        total_count = query.count()
        
        offset = (filters.page - 1) * filters.per_page
        movies = query.offset(offset).limit(filters.per_page).all()
        
        total_pages = (total_count + filters.per_page - 1) // filters.per_page
        
        return {
            "items": movies,
            "total": total_count,
            "page": filters.page,
            "per_page": filters.per_page,
            "total_pages": total_pages
        }
    
    def get_filter_options(self) -> Dict[str, List[str]]:
        """Получить уникальные значения для фильтров"""
        # Типы
        unique_types = self.db.query(distinct(Movie.type))\
            .filter(Movie.type.isnot(None))\
            .order_by(Movie.type)\
            .all()
        
        # Рейтинги
        unique_ratings = self.db.query(distinct(Movie.rating))\
            .filter(Movie.rating.isnot(None))\
            .order_by(Movie.rating)\
            .all()
        
        # Жанры
        unique_listed_in = self.db.query(func.unnest(Movie.listed_in))\
            .distinct()\
            .order_by(func.unnest(Movie.listed_in))\
            .all()
        
        return {
            "type": [item[0] for item in unique_types if item[0]],
            "rating": [item[0] for item in unique_ratings if item[0]],
            "listed_in": [item[0] for item in unique_listed_in if item[0]]
        }
    
    def count(self) -> int:
        """Получить общее количество фильмов"""
        return self.db.query(Movie).count()