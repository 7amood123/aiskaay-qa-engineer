"""Account registration and authentication."""
from hashlib import pbkdf2_hmac
from hmac import compare_digest
from secrets import token_bytes


_PASSWORD_ITERATIONS = 600_000
_SALT_BYTES = 16


class UserStore:
    def __init__(self):
        self._users = {}

    def register(self, username: str, password: str) -> str:
        if not username.strip() or not password:
            raise ValueError("Username and password are required")
        if username in self._users:
            raise ValueError("Username is already registered")
        salt = token_bytes(_SALT_BYTES)
        digest = pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _PASSWORD_ITERATIONS)
        credentials = (salt, _PASSWORD_ITERATIONS, digest)
        if self._users.setdefault(username, credentials) is not credentials:
            raise ValueError("Username is already registered")
        return username

    def authenticate(self, username: str, password: str) -> bool:
        stored = self._users.get(username)
        if stored is None:
            return False
        salt, iterations, digest = stored
        candidate = pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
        return compare_digest(digest, candidate)
