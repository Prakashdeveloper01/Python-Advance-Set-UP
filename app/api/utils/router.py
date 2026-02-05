from fastapi import APIRouter

from app.database.postgresql import create_tables_and_get_names
from app.utils.crypt_utils import decrypt, encrypt
from app.utils.schemas_utils import CustomResponse

utils_router = APIRouter()


@utils_router.get("/init-db", tags=["Utils:Database"])
async def init_db() -> CustomResponse[None]:
    """Initialize the database by creating all tables defined in the models."""
    await create_tables_and_get_names()
    return CustomResponse(
        status="1", status_code=200, message="Database initialized successfully"
    )


@utils_router.get("/encrypt-value", tags=["Encrypt"])
async def encrypt_value(value: str):
    """Encrypt value."""
    return CustomResponse(
        status="1",
        status_code=200,
        message="Data encrypted Successfully",
        data=encrypt(value),
    )


@utils_router.get("/decrypt-value", tags=["Encrypt"])
async def decrypt_value(value: str):
    """Encrypt value."""
    return CustomResponse(
        status="1",
        status_code=200,
        message="Data decrypted Successfully",
        data=decrypt(value),
    )
