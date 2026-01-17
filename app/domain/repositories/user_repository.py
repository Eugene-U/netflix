from typing import Optional
from sqlalchemy.orm import Session
from domain.models import User
from domain.schemas import UserCreate
from core.security import get_password_hash


class UserRepository:
    """Репозиторий для работы с пользователями"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Получить пользователя по ID"""
        return self.db.query(User).filter(User.id == user_id).first()
    
    def get_by_username(self, username: str) -> Optional[User]:
        """Получить пользователя по имени"""
        return self.db.query(User).filter(User.username == username).first()
    
    def create(self, user_data: UserCreate) -> User:
        """Создать нового пользователя"""
        user = User(
            username=user_data.username,
            password_hash=get_password_hash(user_data.password)
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def exists(self, username: str) -> bool:
        """Проверить существование пользователя"""
        return self.db.query(User).filter(User.username == username).first() is not None