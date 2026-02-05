from app.utils.schemas_utils import CustomModel


class LoginRequest(CustomModel):
    """Login Request."""

    email: str
    hashed_password: str
