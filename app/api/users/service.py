from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.users.schema import UserDataResponse, UserRegister, UserUpdateRequest
from app.models.main.users import TblUsers, UsersBaseModel
from app.utils.crypt_utils import encrypt
from app.utils.schemas_utils import CustomResponse


class UserService:
    """Service for user-related DB operations.

    Notes:
    - Expects an AsyncSession instance to be passed in (FastAPI dependency).
    - __init__ is synchronous; async work happens in async methods.
    """

    def __init__(self, db: AsyncSession):
        self.db = db

    async def register_user(self, user_data: UserRegister) -> CustomResponse[None]:
        """Register a new user in the database using AsyncSession."""

        new_user = UsersBaseModel.model_validate(user_data)
        new_user.email = encrypt(user_data.email)
        new_user.mobile_no = encrypt(user_data.mobile_no)
        # Add and commit using the async session
        await TblUsers.create(new_user, self.db)
        await self.db.commit()

        return CustomResponse(
            status="1",
            status_code=201,
            message="User registered successfully",
            data=None,
        )

    async def get_all_user(self, user_id: UUID | None = None):
        users_data = await TblUsers.get_users(self.db, user_id)
        if user_id and not users_data:
            raise HTTPException(status_code=404, detail="User not found")
        data = [UserDataResponse.model_validate(user) for user in users_data]
        return CustomResponse(
            status="1", status_code=201, message="Users fetched successfully", data=data
        )

    async def update_user(self, update_data: UserUpdateRequest) -> CustomResponse[None]:
        """Update user."""
        users_data = await TblUsers.get_users(self.db, update_data.id)
        if not users_data:
            raise HTTPException(status_code=404, detail="User not found")
        update_details = UsersBaseModel.model_validate(update_data)
        if update_data.email:
            update_details.email = encrypt(update_data.email)
        if update_data.mobile_no:
            update_details.mobile_no = encrypt(update_data.mobile_no)
        await TblUsers.update(update_details, self.db)
        await self.db.commit()
        return CustomResponse(
            status="1", status_code=200, message="User details updated successfully"
        )
