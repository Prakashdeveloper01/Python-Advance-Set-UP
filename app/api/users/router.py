from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.users.schema import UserRegister, UserUpdateRequest
from app.api.users.service import UserService
from app.database.postgresql import get_db

router = APIRouter()


@router.get("/users/me")
async def read_current_user(
    db: Annotated[AsyncSession, Depends(get_db)],
    user_id: Annotated[UUID | None, Query()] = None,
):
    return await UserService(db).get_all_user(user_id)


@router.post("/users/register")
async def register_user(
    user_data: UserRegister, db: Annotated[AsyncSession, Depends(get_db)]
):
    return await UserService(db).register_user(user_data)


@router.put("/update-details")
async def update_user_details(
    user_data: UserUpdateRequest, db: Annotated[AsyncSession, Depends(get_db)]
):
    """Update user details."""
    return await UserService(db).update_user(user_data)
