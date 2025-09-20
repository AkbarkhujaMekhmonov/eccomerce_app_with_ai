import secrets
from typing import Dict, Set

# Very simple in-memory auth store
USERS = {"+998943523151": "111", "+2222222222": "password2"}
TOKENS: Dict[str, str] = {}  # token -> phone
USER_LIKES: Dict[str, Set[int]] = {}  # phone -> product ids


def login(phone: str, password: str) -> str | None:
    if USERS.get(phone) == password:
        # Reuse token if exists
        for t, p in TOKENS.items():
            if p == phone:
                return t
        token = secrets.token_hex(16)
        TOKENS[token] = phone
        return token
    return None

def get_phone_by_token(token: str) -> str | None:
    return TOKENS.get(token)

def like_product(phone: str, product_id: int):
    USER_LIKES.setdefault(phone, set()).add(product_id)

def get_likes(phone: str) -> Set[int]:
    return USER_LIKES.get(phone, set())
