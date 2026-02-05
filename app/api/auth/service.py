from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.auth.schema import LoginRequest
from app.models.main.users import TblUsers
from app.utils.crypt_utils import verify_password
from app.utils.schemas_utils import CheckFieldModel, CustomResponse


class AuthService:
    """Auth Service."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def login(self, login_request: LoginRequest) -> CustomResponse[None]:
        """Login Functionality."""
        filters = CheckFieldModel.model_validate(login_request)
        user_data = await TblUsers.get_by_filter(filters, self.db)
        if not user_data:
            raise HTTPException(status_code=404, detail="User not found")
        if not verify_password(
            login_request.hashed_password, str(user_data.hashed_password)
        ):
            raise HTTPException(status_code=404, detail="Password is not correct")
        return CustomResponse(status="1", status_code=200, message="Success")
