import uuid
from datetime import UTC, datetime

from pydantic import Field
from sqlalchemy import (
    UUID,
    Boolean,
    Column,
    ColumnElement,
    DateTime,
    String,
    or_,
    select,
    text,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.base_class import Base
from app.utils.crypt_utils import encrypt
from app.utils.schemas_utils import CheckFieldModel, CustomModel


class UsersBaseModel(CustomModel):
    """Base model for user-related data."""

    id: uuid.UUID | None = Field(default=None)
    username: str | None = Field(default=None)
    email: str | None = Field(default=None)
    mobile_no: str | None = Field(default=None)
    hashed_password: str | None = Field(default=None)
    is_active: bool | None = Field(default=True)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)


class TblUsers(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=False), primary_key=True, default=uuid.uuid4)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    mobile_no = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime, nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
        onupdate=lambda: datetime.now(UTC),
    )

    @classmethod
    async def create(cls, data: UsersBaseModel, db: AsyncSession):
        """Create new record."""
        data_dict = data.model_dump()
        new_data = cls(**data_dict)
        db.add(new_data)
        await db.flush()
        return new_data

    @classmethod
    async def get_users(cls, db: AsyncSession, user_id: uuid.UUID | None = None):
        """Get users."""
        stmt = select(cls)
        if user_id:
            stmt = stmt.where(cls.id == user_id)
        result = await db.execute(stmt)
        data = result.scalars().all()
        return data

    @classmethod
    async def update(cls, data: UsersBaseModel, db: AsyncSession):
        """Update user details."""
        result = await db.execute(select(cls).where(cls.id == data.id))
        user = result.scalar_one_or_none()
        update_data = data.model_dump(exclude_unset=True, exclude_none=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        return user

    @classmethod
    async def get_by_filter(
        cls, filters: CheckFieldModel, db: AsyncSession
    ) -> "TblUsers | None":
        """Get record by filter."""
        conditions: list[ColumnElement[bool]] = []

        if filters.email:
            conditions.append(cls.email == encrypt(filters.email))

        if filters.mobile_no:
            conditions.append(cls.mobile_no == encrypt(filters.mobile_no))

        if not conditions:
            return None

        stmt = select(cls).where(or_(*conditions)).limit(1)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()
