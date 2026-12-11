import jwt
from config.settings import SECRET_KEY
from models.task import User


def verify_token(token: str) -> User | None:
    if not token:
        return None
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return User(
            user_id=payload.get("user_id", 1),
            username=payload.get("username", "demo_user"),
            role=payload.get("role", "member"),
        )
    except jwt.InvalidTokenError:
        return None
