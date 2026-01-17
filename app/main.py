from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import logging

from core.database import engine, Base
from domain.models import User, Movie
from services.loader_service import DataLoaderService
from api.routers import auth_router, movies_router
from utils.logger import setup_logging


logger = setup_logging("fastapi-app", logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Контекст жизненного цикла приложения
    
    Выполняется при запуске и завершении приложения
    """
    logger.info("Приложение запускается...")
    
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Таблицы в БД созданы/проверены")
        
        loader = DataLoaderService()
        stats = loader.load_from_csv()
        
        if stats.get("loaded_rows", 0) > 0:
            logger.info(f"Загружено {stats['loaded_rows']} фильмов из CSV")
        else:
            logger.info("Данные уже загружены или произошла ошибка")
            
        if stats.get("errors", 0) > 0:
            logger.warning(f"Найдено {stats['errors']} ошибок при загрузке данных")
        
    except Exception as e:
        logger.error(f"Ошибка при инициализации приложения: {e}")
    
    yield
    
    logger.info("Приложение завершает работу...")


app = FastAPI(
    title="Netflix Movies API",
    description="API для работы с фильмами Netflix",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router)
app.include_router(movies_router)


@app.get("/health", tags=["health"])
async def health_check():
    """Проверка работоспособности приложения"""
    return {"status": "ok", "message": "Service is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )