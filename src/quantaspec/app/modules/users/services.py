import uuid
from quantaspec.app.core.exceptions.errors import ConflictError, UnauthorizedError
from quantaspec.app.core.security import (
    create_access_token,
    decode_access_token,
    hash_pass,
    verify_pass
)
from quantaspec.app.modules.users.models import User
from quantaspec.app.modules.users.repositories import UserRepository
from quantaspec.app.modules.users.schemas import Token, UserCreate, UserRead,UserRoleUpdate


class UserService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, data: UserCreate):
        email = data.email.lower()

        if await self.repo.get_by_email(email):
            raise ConflictError("User", email)

        user = User(email=email, password=hash_pass(data.password))

        return UserRead.model_validate(await self.repo.add(user))

    async def update_role(self, email: str, data:UserRoleUpdate):
        user = await self.repo.get_by_email(email.lower())
        if user is None:
            raise UnauthorizedError("Incorrect email")

        user.role= data.role
        updated = await self.repo.save(user)
        return UserRead.model_validate(updated)

    async def list_users(self) -> list[UserRead]:
        users = await self.repo.get_all_users()
        return [UserRead.model_validate(u) for u in users]
        

    async def login(self, email: str, password: str):
        user = await self.repo.get_by_email(email.lower())
       
        if user is None or not verify_pass(password, user.password):
            raise UnauthorizedError("Incorrect email or password")

        if not user.is_active:
            raise UnauthorizedError("Account is disabled")

        return Token(access_token=create_access_token(str(user.id)))

    async def get_user_by_token(self, token: str):
        payload = decode_access_token(token)

        if payload is None:
            raise UnauthorizedError("Invalid or expired token")
        
        user: User | None = await self.repo.get_by_id(uuid.UUID(payload["sub"]))

        if user is None or not user.is_active:
            raise UnauthorizedError("Invalid or expired token")

        return user