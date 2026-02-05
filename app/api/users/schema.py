from datetime import datetime
from uuid import UUID

from pydantic import Field, field_validator

from app.utils.crypt_utils import decrypt
from app.utils.schemas_utils import CustomModel


class UserRegister(CustomModel):
    """Schema for user registration."""

    email: str
    username: str
    mobile_no: str
    hashed_password: str


class UserDataResponse(CustomModel):
    """User Data Response."""

    id: UUID | None = Field(default=None)
    username: str | None = Field(default=None)
    email: str | None = Field(default=None)
    mobile_no: str | None = Field(default=None)
    is_active: bool | None = Field(default=True)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)

    @field_validator("email", "mobile_no", mode="before")
    def decrypt_value(cls, value: str):
        if value:
            return decrypt(value)
        return value


class UserUpdateRequest(CustomModel):
    """Schema for user registration."""

    id: UUID
    email: str | None = Field(default=None)
    username: str | None = Field(default=None)
    mobile_no: str | None = Field(default=None)
