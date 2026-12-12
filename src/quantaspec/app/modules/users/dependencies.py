from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from quantaspec.app.core.exceptions.errors import ForbiddenError
from quantaspec.app.db.session import SessionDep
from quantaspec.app.modules.users.models import Role, User
from quantaspec.app.modules.users.repositories import UserRepository
from quantaspec.app.modules.users.services import UserService

def get_user_service(session: SessionDep):
    return UserService(UserRepository(session))

UserServiceDep = Annotated[UserService, Depends(get_user_service)]

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], service: UserServiceDep):
    return await service.get_user_by_token(token)

CurrentUserDep = Annotated[User, Depends(get_current_user)]

async def require_admin(user: CurrentUserDep):
    if user.role != Role.ADMIN:
        raise ForbiddenError("Admins Only")

    return user

AdminDep = Annotated[User, Depends(require_admin)]

async def require_editor_admin(user: CurrentUserDep):
    if user.role != Role.ADMIN and user.role != Role.EDITOR:
        raise ForbiddenError("Admins and Editor Only")

    return user

AdminEditorDep = Annotated[User, Depends(require_editor_admin)]