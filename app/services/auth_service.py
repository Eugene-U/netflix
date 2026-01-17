from typing import Optional, Tuple
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from domain.repositories import UserRepository
from domain.schemas import UserCreate, UserLogin, Token
from core.security import (
    verify_password, 
    create_access_token, 
    verify_token
)
from core.config import settings


class AuthService:
    """Сервис для аутентификации и авторизации"""
    
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)
    
    def register_user(self, user_data: UserCreate) -> Tuple[bool, str]:
        """
        Регистрация нового пользователя
        
        Returns:
            Tuple[успех, сообщение]
        """
        if self.user_repo.exists(user_data.username):
            return False, "Пользователь уже существует"
        
        self.user_repo.create(user_data)
        return True, "Успешная регистрация"
    
    def authenticate_user(self, login_data: UserLogin) -> Optional[Token]:
        """
        Аутентификация пользователя
        
        Returns:
            Токен или None если аутентификация не удалась
        """
        user = self.user_repo.get_by_username(login_data.username)
        
        if not user:
            return None
        
        if not verify_password(login_data.password, user.password_hash):
            return None
        
        access_token = create_access_token(
            data={"sub": user.username, "user_id": user.id}
        )
        
        return Token(access_token=access_token)
    
    def verify_access_token(self, token: str) -> Optional[dict]:
        """
        Верификация токена доступа
        
        Returns:
            payload токена или None
        """
        return verify_token(token)
    
    def get_current_user(self, token: str, db: Session) -> Optional[dict]:
        """
        Получение текущего пользователя по токену
        
        Returns:
            Данные пользователя или None
        """
        payload = self.verify_access_token(token)
        if not payload:
            return None
        
        username: str = payload.get("sub")
        if not username:
            return None
        
        user = self.user_repo.get_by_username(username)
        if not user:
            return None
        
        return {
            "id": user.id,
            "username": user.username
        }