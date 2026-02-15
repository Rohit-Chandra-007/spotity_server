from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import auth_middleware, get_db
from app.repositories.user_repository import UserRepository
from app.schemas.auth import CreateUser, LoginUser
from app.schemas.user import UserRead
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/sign-up", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user: CreateUser, db: Session = Depends(get_db)):
    service = AuthService(UserRepository(db))
    return service.create_user(
        name=user.name, email=str(user.email), password=user.password
    )


@router.post("/sign-in", status_code=status.HTTP_200_OK)
def login_user(user: LoginUser, db: Session = Depends(get_db)):
    service = AuthService(UserRepository(db))
    return service.login_user(email=str(user.email), password=user.password)


@router.get("/", response_model=UserRead)
def get_user_data(user_dict=Depends(auth_middleware), db: Session = Depends(get_db)):
    service = AuthService(UserRepository(db))
    return service.get_current_user(user_id=user_dict["uid"])
