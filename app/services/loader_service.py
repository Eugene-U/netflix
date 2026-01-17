import pandas as pd
from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
import logging

from domain.repositories import MovieRepository
from utils.parsers import parse_list, parse_date
from core.database import SessionLocal


logger = logging.getLogger(__name__)


class DataLoaderService:
    """Сервис для загрузки данных из CSV"""
    
    def __init__(self, db: Session = None):
        self.db = db or SessionLocal()
        self.movie_repo = MovieRepository(self.db)
    
    def load_from_csv(self, filepath: str = "data/netflix.csv") -> Dict[str, Any]:
        """
        Загрузить данные из CSV файла
        
        Args:
            filepath: Путь к CSV файлу
            
        Returns:
            Статистика загрузки
        """
        stats = {
            "total_rows": 0,
            "loaded_rows": 0,
            "errors": 0,
            "error_messages": []
        }
        
        try:
            if self.movie_repo.count() > 0:
                logger.info("Данные уже загружены, пропускаем загрузку")
                return {"message": "Данные уже загружены", **stats}
            
            df = pd.read_csv(filepath)
            stats["total_rows"] = len(df)
            
            movies_data = []
            for idx, row in df.iterrows():
                try:
                    movie_data = self._parse_row(row)
                    if movie_data:
                        movies_data.append(movie_data)
                        stats["loaded_rows"] += 1
                except Exception as e:
                    stats["errors"] += 1
                    error_msg = f"Ошибка в строке {idx}: {e}"
                    stats["error_messages"].append(error_msg)
                    logger.error(error_msg)
            
            if movies_data:
                self.movie_repo.create_many(movies_data)
                logger.info(f"Загружено {stats['loaded_rows']} фильмов")
            
            return stats
            
        except Exception as e:
            error_msg = f"Ошибка при загрузке CSV: {e}"
            logger.error(error_msg)
            stats["errors"] += 1
            stats["error_messages"].append(error_msg)
            return stats
            
        finally:
            if not self.db:
                self.db.close()
    
    def _parse_row(self, row: pd.Series) -> Optional[Dict[str, Any]]:
        """
        Парсит строку из CSV
        
        Returns:
            Словарь с данными фильма или None
        """
        movie_data = {
            "show_id": str(row.get("show_id", "")).strip(),
            "type": str(row.get("type", "")).strip(),
            "title": str(row.get("title", "")).strip(),
            "director": parse_list(row.get("director")),
            "cast": parse_list(row.get("cast")),
            "country": parse_list(row.get("country")),
            "date_added": parse_date(row.get("date_added")),
            "release_year": int(row.get("release_year", 0)),
            "rating": str(row.get("rating", "")).strip(),
            "duration": str(row.get("duration", "")).strip(),
            "listed_in": parse_list(row.get("listed_in")),
            "description": str(row.get("description", "")).strip()
        }
        
        if not movie_data["show_id"] or not movie_data["title"]:
            raise ValueError("Отсутствуют обязательные поля: show_id или title")
        
        return movie_data
    
    def clear_data(self) -> Dict[str, Any]:
        """
        Очистить все данные из таблицы фильмов
        
        Returns:
            Статистика очистки
        """
        try:
            # В реальном приложении нужно было бы использовать db.query(Movie).delete()
            # Но так как мы используем репозиторий, добавим метод очистки
            # Пока просто возвращаем заглушку
            logger.warning("Метод clear_data требует реализации")
            return {"message": "Метод требует реализации"}
        except Exception as e:
            logger.error(f"Ошибка при очистке данных: {e}")
            return {"error": str(e)}