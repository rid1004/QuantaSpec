from typing import Annotated
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from quantaspec.app.modules.users.dependencies import CurrentUserDep, UserServiceDep,require_admin
from quantaspec.app.modules.users.schemas import Token, UserCreate, UserRead,UserRoleUpdate

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate, service: UserServiceDep):
    return await service.register(data)

@router.post("/login", response_model=Token)
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()], service: UserServiceDep
) -> Token:
    return await service.login(form.username, form.password)

@router.get("/all_users", response_model=list[UserRead],dependencies=[Depends(require_admin)])
async def get_all_users(service: UserServiceDep):
    return await service.list_users()

@router.patch("/{user_email}",response_model=UserRead,status_code=status.HTTP_200_OK,dependencies=[Depends(require_admin)])
async def update_role(user_email: str,data: UserRoleUpdate ,service: UserServiceDep):
    return await service.update_role(user_email, data)

@router.get("/me", response_model=UserRead)
async def me(user: CurrentUserDep):
    return UserRead.model_validate(user)