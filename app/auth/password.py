from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str) -> str:
    """
    Hash a plain-text password.

    Prevent hashing an already hashed bcrypt password.
    """
    if password.startswith("$2a$") or \
       password.startswith("$2b$") or \
       password.startswith("$2y$"):
        return password

    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    return pwd_context.verify(
        plain_password,
        hashed_password
    )