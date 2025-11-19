from jose import JWTError, jwt
import os

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_EXPIRATION_TIME_MINUTES = int(os.getenv("JWT_EXPIRATION_TIME_MINUTES", 5))
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRATION_TIME_MINUTES", 5))

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcript.checkpw(plain_text_password, hashed_password)