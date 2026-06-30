from passlib.context import CryptContext
from jose import jwt
from datetime import datetime,timedelta


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

SECRET_KEY = "restaurantsecretkey"

ALGORITHM = "HS256"


def hash_password(password):

    return pwd_context.hash(password)


def verify_password(plain,hashed):

    return pwd_context.verify(
        plain,
        hashed
    )


def create_access_token(data):

    expire = datetime.utcnow() + timedelta(hours=1)

    payload = data.copy()

    payload.update({
        "exp":expire
    })

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )