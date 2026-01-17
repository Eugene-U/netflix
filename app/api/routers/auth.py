from fastapi import APIRouter, Request, Form, Depends, HTTPException, status
from fastapi.responses import RedirectResponse, HTMLResponse
from sqlalchemy.orm import Session
from jinja2 import Environment, FileSystemLoader

from core.database import get_db
from api.dependencies import get_auth_service
from domain.schemas import UserCreate, UserLogin
from services import AuthService

router = APIRouter(prefix="", tags=["auth"])

env = Environment(loader=FileSystemLoader("api/templates"))


@router.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    """Страница авторизации"""
    error = request.query_params.get("error", "")
    success = request.query_params.get("success", "")
    
    template = env.get_template("login.html")
    return HTMLResponse(template.render(
        request=request,
        error=error,
        success=success
    ))


@router.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Вход пользователя"""
    login_data = UserLogin(username=username, password=password)
    token_data = auth_service.authenticate_user(login_data)
    
    if not token_data:
        return RedirectResponse(
            "/?error=Неверные+данные",
            status_code=status.HTTP_302_FOUND
        )
    
    response = RedirectResponse(
        "/movies",
        status_code=status.HTTP_302_FOUND
    )
    response.set_cookie(
        key="token",
        value=token_data.access_token,
        httponly=True,
        max_age=30 * 60
    )
    return response


@router.post("/register")
async def register(
    username: str = Form(...),
    password: str = Form(...),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Регистрация пользователя"""
    user_data = UserCreate(username=username, password=password)
    success, message = auth_service.register_user(user_data)
    
    if not success:
        return RedirectResponse(
            f"/?error={message.replace(' ', '+')}",
            status_code=status.HTTP_302_FOUND
        )
    
    return RedirectResponse(
        f"/?success={message.replace(' ', '+')}",
        status_code=status.HTTP_302_FOUND
    )